# A uniform inverse at a new circle

## Y10. Statement and error norm

We give the estimates for a smallest circle $R$ at a fixed solution with all seam orders, as $R\downarrow0$. All previous radii are held fixed. In (Y.19) put
$$
    u_j(\theta)=\sum_l a_{j,l}e^{-\chi(R)|l|}e^{il\theta},
                    \qquad \|u_j\|_{\chi(R)}=\|a_j\|_2 .
$$
Use the angular operators
$$
        J_K=1+K|D_\theta|,\qquad D_K=K\partial_\theta J_K^{-1},
$$
where $|D_\theta|$ has symbol $|l|$. All angular norms in this part are (Y.4) at $\nu=\chi(R)$. For a longitudinal and a transverse output $(X_0,X_1)$ use the norm
$$
    \|K J_K^{-1}X_0\|_\nu+
    \inf\{\|f\|_\nu+\|g\|_\nu:
                        X_1=K f+\omega D_K g\}.                    \tag{Y.21}
$$
The functions can be taken even for the even outputs here. At fixed $K>0$ the transverse norm is equivalent to (Y.4), with upper bound $K^{-1}$ in this comparison. The infimum is attained by the orthogonal complement of the closed kernel in the two-function Hilbert space if one uses the equivalent square-sum convention. Thus a bounded linear splitting is available.

Consider the true derivative in (Y.19), for $p_Q-p_E$ divided by $2R$, projected by (Y.8). Then
$$
 \begin{split}
           K J_K^{-1}X_0 &= u_0+e_0,\\
           X_1&= R\lambda u_1+\omega D_K u_2
                         +K\lambda B(a)+K e_1+\omega D_K e_2,     \tag{Y.22}\\
        \|B(a)\|_\nu&\le C(1+|\log\tau|)\|a\|_2,\qquad
        \sum_j\|e_j\|_\nu
           \le \big(C\tau+o_{R\to0;\tau}(1)\big)\|a\|_2 .
 \end{split}
$$
Here $B$ is linear and all constants can be chosen uniformly in the indicated compact interval of $d$ with $d_{\max}$ small. We first use finite angular inputs and then extend by continuity. We prove (Y.22) in Y11–Y13.

It gives a bounded right inverse in (Y.21) with constant independent of small $R$. Indeed solve first the longitudinal and transverse principal equations without $B,e$. For target $K f+\omega D_K g$ use
$$
       u_1=\tau\,\frac{\lambda f}{\lambda^2+\omega^2},\qquad
       u_2=g+J_K\partial_\theta^{-1}
                          \frac{\omega f}{\lambda^2+\omega^2}.     \tag{Y.23}
$$
The argument of the zero-mean primitive is odd, and $J_K\partial_\theta^{-1}$ is bounded on zero-mean data. These multiplication operators are uniformly bounded by Y3. An even $K\lambda B(a)$ term is corrected directly by an increment of size $\tau\|B(a)\|_\nu$ to $u_1$ with the appropriate sign. Thus successive corrections in the input norm contract after choosing $\tau$ small, then $R$ small. This proves the right inverse. The use of the full transverse splitting avoids treating the second term of (Y.22) as small when $K|l|$ is large.

We give two conventions for the estimates. The contribution of one input mode, after shifting the output to either line in (Y.4), will be written $a_{j,l}e^{il\theta}$ times a multiplier which can depend on $\theta$. A uniform bound $C$ on that multiplier and its first four derivatives in $\theta$ gives operator norm at most $C'C$ by Fourier convolution with $(1+|m|)^{-4}$ on both lines. A multiplier bound $C(1+K|l|)$ costs the same after output $J_K^{-1}$; the ratio for frequencies $l,l+m$ is bounded by $1+|m|$. For an odd output a multiplier bound
$$
                            C\min(K|l|,1)
$$
costs the same after output $D_K^{-1}$ on nonzero modes: the analogous ratio is bounded by $2(1+|m|)$ when $l+m\ne0$. All odd outputs used this way below come before multiplication by $\omega$. Their parity refers to **real** angular arguments, before the two analytic shifts. For example the angular convolution against a rotational kernel times $\sin q$ is odd on even data. All the estimates on shifted copies of the same expressions give the required norms of the unshifted distributions, by testing Fourier coefficients and continuation in the shift parameter. Any division of an expression into shifted estimates without an analytic splitting will only be used to bound a whole expression which does have this continuation.

Also, the kernels on earlier fixed circles can use the same estimates with constants depending on those circles. In continuity arguments the estimates for a fixed radius allow ordinary small errors depending on that radius, **except** for an order-one transverse leakage. That leakage is absent identically. At the common observation the two negative outward maps have exactly the same homogeneous principal kernel, including the scalar speed factor. This follows from their identical tangent metric, also on the shifts by continuation. Consequently their sum on the constant source pressures at the point is parallel to $P$ and is killed by $T$. This cancellation is needed even for a difference of pressures smaller than every fixed power of $R$.

## Y11. The explicit flat terms

Take $k=K|l|$ and write $\mu(k)=\min(k,1)$. On the shift with sign $\delta=1,-1$ the angular factor at the source, with $e^{il\theta}$ removed, is
$$
                 e^{ilq} e^{-(|l|+\delta l)\chi(s)}.              \tag{Y.24}
$$
Its modulus is at most one. In the complete flat terms, with the smooth angular weight temporarily replaced by a polynomial in the **unwrapped** $Q=q+i\delta(\chi(s)-\chi(R))$, periodize the product with its kernel. In the integral in $q$ this uses the whole real line. For the constant and linear weight we can move the line of integration to the real axis and obtain the common factor
$$
                  e^{-(|l|+\delta l)\chi(R)}
                  e^{-d k t-|l|(\sigma(s)-\sigma(R))}.             \tag{Y.25}
$$
Indeed $|\chi(s)-\chi(R)|\le c|s-R|$ with $c<1/4$ in the collar, so no singularity is crossed. For each $t\ne0$ the identity follows by Cauchy's formula, and the first moment in (Y.18) uses its symmetric finite limit in $t$. For this use of iterated integration, a smooth even deletion at the origin and symmetric deletion of $|t|<\eta$ give the same limit: their linear contribution against the frozen even principal part vanishes by simultaneous reversal, and the remainder is integrable. The linear term on the angular line will be justified by the complete quadrant comparison in Y12.

For the direct kernel take the longitudinal source equal to one, and in (Y.9) keep $\lambda(s^2-R^2)/2$ and $\omega Q$. Drop $\mathcal B_R-1$ and the flat difference in (Y.25) for this leading calculation. The longitudinal row has factor $K^{-1}$ and uses the first integral in (Y.18). The radial row has factor $R\lambda$ and uses the second integral. The linear angular row uses $-i\,{\rm sgn}(l)\partial_k m_k$ multiplied by $\omega$. Thus (Y.18) gives exactly the three principal entries in (Y.22). Both copies of the direct kernel were used, explaining the factor in (Y.16).

We record the error estimates for this calculation. On the real collar the multiplier $\mathcal B_R-1$ is bounded by $C_\tau R|t|$ times a fixed polynomial in $v$. The flat exponential difference in (Y.25) can be removed against the decaying kernel transforms with error bounded by a factor
$$
          C_{N,\tau}R^N(1+|t|)^N k|t|\, e^{c k|t|}
$$
for any fixed $N$ (increase the polynomial power if needed), with $c$ as small as desired by reducing the collar. This follows from the flat derivative bound of $\sigma$. These changes cost $O_\tau(R)$ in the first normalized moment and the radial moment, by the estimates in Y7 after the substitution $x=kt$ for $k>1$. In the angular moment divided by $\mu(k)$ they cost at most $C_\tau R(1+|\log R|)$, since every nonzero frequency has $k\ge K$. For frequency zero the linear term itself is zero. The truncated tails beyond the collar are smaller than any power of $R$ with the same conventions. Concretely, for large $k$ the exponential decay in $k|t|$ beats all polynomial frequency factors. For $k\le1$ the radial weight has rapid decay and the logarithmic bound suffices.

The image and opposite-ray terms are treated as follows. Before the $t$ integration, the same-face image has transform $m_k(2/\tau+t)$ in the units of (Y.16), with $2/\tau+t\ge1/\tau$. At the opposite wall the transform is a fixed numerical multiple of the transform of
$$
        \tau^{-2}v\,(\tau^{-2}(1+v^2)+y^2)^{-5/2}.
$$
Thus the longitudinal and the radial moments are $O(\tau^2)$, using bounded moments of the weight for $k\le1$, and the extra decay $e^{-c k(1+v)/\tau}$ for large $k$, which absorbs also $e^{-dkt}$ for the small $d$ in Y7. This gives $O(\tau)$ in the transverse norm after the radial factor $R$. The angular derivatives of the transforms, divided by $\mu(k)$ and integrated against the profiles, are $O(\tau)+o_{R\to0;\tau}(1)$. Here the zero means (Y.17) are important. The preceding small changes from (Y.25) and $\mathcal B_R$ again cost $o_{R\to0;\tau}(1)$. For the unmodified weights subtract the value at $t=0$ of the differentiated transform times $e^{-dkt}$. For the image the bound for its $t$ derivative is
$$
 C\frac{k}{\mu(k)}
 \left[\frac{1}{2/\tau+t}
         + d k(1+|\log(k(2/\tau+t))|)\right] e^{-c k(2/\tau+t)}
$$
when $k>0$. This follows by the integral for $g$ in Y7; differentiating $g$ in its squared argument gives a constant multiple of $f$. It is at most $C\tau$, with rapid decay also in $k$ for $k>1$. For the opposite wall rescale $y$ by $(1+v^2)^{1/2}/\tau$. The transform is $\tau^2 v/(1+v^2)^2$ times a fixed constant times the Fourier transform of $(1+y^2)^{-5/2}$ at $k(1+v^2)^{1/2}/\tau$. The latter transform has bounded second derivative, first derivative zero at zero and exponential decay with its first two derivatives at infinity, by a contour shift of size $1/2$. Differentiation in $k$ and then $t$ gives the same $O(\tau)$ bound after dividing by $\mu(k)$, including the damping factor. Integration against the signed zero-mean profile proves the claim. These angular errors occur with factor $\omega$ and are odd before that multiplication. Y10 now puts them in the required error norm.

## Y12. Estimates for integration against the actual kernels

We supply the bounds behind the remaining errors in (Y.22). In this step the large-frequency estimates use (Y.24), with its bounded modulus, directly on the shifted kernels. There is no unproved exponential estimate on the unknown geometry. Use the same estimates after four simultaneous angular derivatives as in Y4. Throughout, the pressure already carries its factor $s/R$ which cancels the divisor of (Y.19).

For the integration with a mode profile we give details of a dyadic estimate. On a smooth dyadic shell $\ell\asymp L$, write $h=L/K$. An integrand of kernel order $D_L L^{-3}$ with an extra factor bounded by $C L^j$, with $q$ derivatives costing $C/L$ each, has the following absolute bound after the two integrations in the wall variables:
$$
 C D_L L^{j-1}
 \min(1,h^{-1})\,
 \sum_{p=1,2,4,6}\langle k\rangle^{\min(p,4)}\min(1,h)^p
                                  (1+kh)^{-10}.                   \tag{Y.26}
$$
In this formula on the right $D_L$ may be replaced by $\min(1,R/L)^{3/2}$ when $L\ge K$, with a changed constant: use $s/R=1+\tau t$ and the available rapid weights for the other $3/4$ power. To prove (Y.26), at $kh>1$ integrate ten times by parts in $q$ against $e^{ilq}$. The scaled cutoff costs $O(L^{-1})$ per derivative, and the remaining angular exponent in (Y.24) has no $q$ dependence. The integration length in $q$ is of order $L$; the effective integration length in $s$ after the profile bound is at most $C\min(K,L)$. For $h<1$ use the vanishing at $t=0$ and $|t|\le C h$, and otherwise integrate the rapid profile with any fixed polynomial weights. For the new smallest circle the factors from (Y.20) are bounded by fixed polynomials in $v$, uniformly as $R$ decreases. This proves the bound. Fixed separated smooth terms obey the same estimates with $L$ fixed and the appropriate edge gains. Away from the whole collar (Y.19) is rapidly small in every fixed norm as $R\to0$, also on the shifted charts there. Indeed the full shift can be kept on a smaller collar and reduced before leaving a larger one. Where it is reduced but still close to the full shift the estimate with (Y.24) and integration by parts applies, with fixed separation. On the remaining compact part use the unshifted rapid bound and the inverse estimates. No derivative in the output angle requires differentiating $e^{il\theta}$ in the multiplier convention of Y10.

We list consequences, summing dyadic shells. For $j=1$ the sum is bounded uniformly in $k$ for fixed $\tau$. For $h<1$ the factor from the profiles is bounded by $C\sum_{p=1}^6 (\langle k\rangle h)^p(1+kh)^{-10}$, and for $h\ge1$ use $C h^{-1}$. For $j=2$ the sum is $O(K(1+|\log\tau|))$ uniformly: between $K$ and $R$ each shell costs $O(K)$, and farther shells have the extra factor $(R/L)^{3/2}$. For $j=3$ it is $O(KR)$ using that same far factor. Bounds with one angular derivative of a coefficient on a shell are meant in the scaled sense stated above, and higher derivatives may be used up to the ten integrations. For $j=0$ an order-zero smooth factor gives $O_\tau(\langle k\rangle/K)$ provided the kernel near the diagonal has the even principal part of Y4. In fact the direct sum for $L<K/\langle k\rangle$ loses the linear term. On these shells subtract the contribution of the first radial linear term of the profile with all smooth factors frozen at the observation, against the homogeneous principal kernel. This is zero with an even shell cutoff. The residual gains $C\langle k\rangle h$ on the dangerous term from the Taylor difference of the profile, $e^{ilq}$ or the other exponential in (Y.24). Derivatives of the latter in $s$ cost $O(|l|)$ in absolute value. The next singularity bounded by $C L^{-2}$ is already covered by $j=1$. For a kernel difference of power $a_0$ in Y6 the corresponding contribution on $\ell<cR$ for $j=0$ is at most
$$
                C_\tau(R^{a_0}\langle k\rangle/K+R^{a_0-1}).
$$
One may always use even cutoffs at the singularity and fixed smooth partitions elsewhere. These arguments justify the absolute estimates after the indicated compensation for principal values.

For $K_{\rm rot}-K_{\rm fl}$ multiplying $\sin Q$ there is a stronger, useful bound
$$
                 C_\tau R\,\mu(k)                                 \tag{Y.27}
$$
per input mode, before multiplication by $\omega$. For $k\ge1$ sum (Y.26) with $j=1$ and the additional factor $R+L$ of (Y.13). For $k<1$, use (Y.14) first to replace $e^{ilq}$ in the angular integral by $e^{ilq}-1$. Use absolute integration with no angular integration by parts. Dividing by $k$ costs at most $L/K$ on each shell and the assertion for $k=0$ is immediate. On the shells $L\le R$ the summed bound is $C_\tau R$. For $L\ge R$ it is bounded by the sum of $C(R+L)(R/L)^{3/2}$, hence also $O(R)$. This proves (Y.27). The argument applies to the full angular integral on the collar, not to a truncated portion without its cancellation. Outside the chosen collar a radial cutoff of a rotational kernel still has that cancellation.

In passing from $\sin Q$ to the polynomial weight $Q$ in Y11 use the **complete** flat kernels. On the nearby portion the difference is bounded by the $j=3$ estimate. On periodizing, all the distant translates have combined error $O(KR^2)$: the same-face direct term minus its image and the opposite-ray term are $O(Rs(1+|q|)^{-5})$ for large $|q|$ with corresponding derivative bounds. This supplies $O(KR)$ overall, harmless even on dividing by $K$. Replacing $\sin Q$ in only the direct singular term before estimating the image separately by absolute values would not give this bound.

## Y13. Collecting terms and stability

For the longitudinal output the kernel errors (Y.12)–(Y.13), the source error in Y3 and the $j=0,1$ estimates of Y12 cost $o_{R\to0;\tau}(1)$ after applying $KJ_K^{-1}$. For instance a kernel difference with factor $R+L$ costs at most $C_\tau(R\langle k\rangle/K+1)$ before this normalization, using the near-diagonal estimate and for $L\ge cR$ the additional edge powers. The shifted projection uses only bounded fixed derivatives. Y11 gives the other specified errors, proving the first line of (Y.22).

For the transverse output first subtract the two source constants at the observation **together** against their common homogeneous principal term. This cancels exactly as noted in Y10. Any remaining terms involving the differences at the observation from the mean $P$ thus use only the $O(L^{-2})$ remainder with finite powers of $1/R$ at the innermost scales, and fixed inverse powers of $R$ otherwise. The differences and their required angular derivatives are smaller than every power of $R$ by Y3. This gives an arbitrarily small power in the resulting operator. The local scalar kernels can now be used with (Y.9). Remote matrix kernels acting on unprojected pressures are smooth with the product edge gain of Y5; they give $O_\tau(K R^{3/2})$ by direct integration with angular integrations by parts for high $k$. Indeed the retuning terms have bounded derivatives at fixed separated scale and the profiles can be integrated in $s$ with all needed polynomial weights. The same estimates apply to terms from any remote chart interpolation of the analytic velocity.

The errors after (Y.9) use the $j=1,2,3$ sums, since $|Q|\le C\ell$ and $R+s\le C(R+\ell)$ on small shells. They cost $O_\tau(R^2+KR)=o(K)$ at fixed $\tau$. For the linear angular term (Y.12) gives this same error, and (Y.13) uses (Y.27) followed by the $D_K^{-1}$ convention in Y10. For the radial term the error in (Y.13) carries $(R+L)^2 L$ because of the radial difference, also $o(K)$, and (Y.12) is smaller. The quadratic angular term in (Y.9) has coefficient $-3\lambda$ and uses just the $j=2$ bound. Put its entire scalar contribution in $K\lambda B(a)$, using the uniform logarithmic estimate there. All these arguments allow the finite angular differentiations of the multipliers in Y10. Together with Y11 they prove (Y.22).

For a fixed finite list of circles the mapping estimates persist on an open neighborhood in sufficiently many fixed derivatives of the real and shifted graphs. Indeed the direct subtraction using the current mean $P$ remains exact. The resulting order-zero transverse operator and the longitudinal operator measured with $J_K^{-1}$ depend continuously by the proof: the resolvent and frozen-kernel estimates apply to differences by analytic coefficient variation at fixed radii, and the pressure evaluations are continuous by the inverse and local regularity bounds. At fixed radii one may use $K^{-1}\|\,\cdot\,\|_\nu$ for transverse errors. The derivative comparison with an initial graph is in the coordinates of (Y.21) using the continued **current** projections; in particular a change of $P$ need not act as a bounded operator mixing the two output norms. It is the complete derivative evaluated in its own projections that varies continuously. Uniformity in the varying width parameter follows from the same estimates. For a fixed smooth graph with reserved strip all the stated neighborhoods can be chosen on a compact interval of available $d$ values. For the subsequent limiting arguments we will preserve finite strict operator margins on these charts. This concludes the proof of the new-circle inverse.
