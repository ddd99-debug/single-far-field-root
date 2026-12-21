# The frozen Kelvin curvature loss survives exact low-row adjustment

Author addendum to **extension-curvature.md**. This proof uses its notation, (F1)–(F16), and the same old legal obstacle, fixed real phase and physical illumination. We keep the fixed planar harmonic normalization of the new pressure jet. A direction means a real symmetric $2$ by $2$ matrix $M\ne0$, with
$$
                h(Y)=\tfrac12 Y^{\mathsf T} M Y
$$
near zero and a cutoff inside the old planar patch as in §3 there. The result includes the pure trace direction, where a specific nonzero-frequency term is essential.

## Precisely what is tested

For a vertical graph $g$ write $\mathcal Q(g)$ for its true real projected normal pressure, pulled back in the tangential graph coordinates. Use the actual Kelvin height operator $v\mapsto f_v$ of (F2) with any fixed sufficiently small scale $r$. For definiteness choose there
$\chi(\rho)=\chi_*(\rho/r^\beta)$, $\chi_*$ equal to one near zero and supported in $[0,1)$, with $0<\beta<1$. Fix the cutoffs once for the construction. Let $\mathcal P_0$ be the real span of $1,\xi_1,\xi_2$ and $\mathcal P_1$ the high test space of (K7), the orthogonal complement of $\mathcal P_0$ **inside** the closed Kelvin test space. Consider
$$
             g=\epsilon h+t f_v+ f_{\ell(\epsilon,t)},\qquad
                   \ell(\epsilon,t)\in\mathcal P_0                 \tag{G1}
$$
with the three real pressure coefficients through degree one exactly preserved at their original values. Here $\ell(0,0)=0$ and the implicit equation is solved near zero for each $v$.

**Claim.** For each $M\ne0$ this implicit chart exists for all sufficiently small fixed $r$, and
$$
   \sup_{\substack{p,v\ {\rm polynomials\ in}\ \mathcal P_1\\
                        \|p\|_{\mathcal H},\|v\|_{\mathcal H}\le1}}
   \left|L_{p,r}\left(\left.\partial_\epsilon\partial_t
             \mathcal Q(g)\right|_{(0,0)}\right)\right|=\infty .    \tag{G2}
$$
This rules out a bounded first curvature derivative of the infinite high linear response in the specified unchanged Kelvin coordinates, even with the real three-row implicit feedback. It makes no assertion about a new choice of test fields adapted to the curved graph, nor a finite nonzero curvature at which the linear response need not be differentiable in that operator norm.

## 1. Low invertibility and off-diagonal symbols

For $p,v\in\mathcal P_0$ and $r\to0$,
$$
         L_{p,r}(D\mathcal Q(0) f_v)
             =-b r\,\langle p,v\rangle_{\mathcal H}
                      +o(r)\|p\|_{\mathcal H}\|v\|_{\mathcal H}.   \tag{G3}
$$
Indeed the pressure variation at the planar germ is that of the outgoing Dirichlet solution of data $-f_v q$ since $f_v$ is flat. In the local Green formula of (F16) on a **fixed** enclosing hemisphere the outer flux is $O(r^3)$ for bounded low coefficients. The test and first derivatives cost $O(r)$ by (K6), the field and its first derivatives there are $O(r^2)$ by the $L^1$ size of $f_v$ and the separated Green formula. That size follows by Kelvin substitution in (F2), integrable at zero by $B\ge8$. On the plane use (K3), (F1) and $dZ=r^2 R^{-4}d\xi$. The linear pressure gives exactly the integral in (G3) with the cutoff and $S_{1},S_2$ factors. The latter tend uniformly to one since $r/R\le r^\beta$. The cutoff tends pointwise to one. The pressure error has bound $O(r^2)$ times the integral of $|\xi_1|^3 R^{B-3}e^{-2\Psi}$ times two fixed-size low polynomials, hence is $O(r^2)$. This proves (G3). For $p\in\mathcal P_0$ the functionals in (F3) are invertible coordinates of the three low rows at each $r>0$. Thus the ordinary implicit function theorem applies by exterior shape smoothness. No uniform size of this chart as $r\to0$ is needed below.

Write
$$
             M=\tau I+\begin{pmatrix}d&e\\e&-d\end{pmatrix},
                    \qquad \alpha=d+ie .
$$
The multiplier computation of (F7) gives, up to local terms and analytic kernels,
$$
 \Lambda h\Lambda:\quad
    \frac{\tau}{2}\Gamma
       -\frac12[d(\partial_1^2-\partial_2^2)
                                +2e\partial_1\partial_2]\Gamma .  \tag{G4}
$$
Indeed $|\omega|^2/(|\omega|^2-\kappa^2)=1+\kappa^2/(|\omega|^2-\kappa^2)$ in the trace part. The local terms are immaterial on flat inputs. The first term in (G4) uses $\kappa^2\to1$ and does not arise for the Laplace equation.

## 2. The polynomial growth for every quadratic form

Use the even polynomials $p_L$ of §5 of the preceding proof **minus their constant term one** in this section. Thus in the notation of (F10) we sum over even $n\ge2$. Write
$$
 \begin{aligned}
      Q_\alpha&=\sum_{n\ge2}
         \frac{(n+1)b_n}{2^n A_n}
        \left(\bar\alpha\,\zeta^{n+2}+\alpha\,\bar\zeta^{n+2}\right),\\
      Q_*&=\sum_{n\ge2}\frac{b_n}{2^n n A_n}
                                 (\zeta^n+\bar\zeta^n).
 \end{aligned}
$$
For the traceless part of (G4), (F11) holds with $Q_\alpha$ replacing $Q$ and constants depending on the fixed nonzero $\alpha$. In fact $\partial_1\partial_2=i(\partial_z^2-\partial_{\bar z}^2)$ and the factors in (F9) become $\alpha,\bar\alpha$. All estimates on the lower terms are unchanged. The squared angular norm of $Q_\alpha$ is $|\alpha|^2$ times that for $\alpha=1$, and the positive and negative frequencies cannot interact through $\cos^4\theta$ since their separation is at least eight. Within either sign the Fourier coefficients have one common argument. Therefore (F14) holds for $Q_\alpha$ too.

For the trace part alone with $\tau=1$, the corresponding estimate is
$$
          r\left(\tfrac14 Q_*+ E_*\right),\qquad
   \|E_*\|_2\le C\rho^2(1+|\log\rho|)\|Q_*\|_2,                  \tag{G5}
$$
again up to analytic kernels, on each circle $\rho=r/R$ sufficiently small. Indeed the leading term of $\Gamma/2$ is $-(4\pi)^{-1}\log|z-w|$, with pure holomorphic Taylor coefficients $1/(8\pi n z^n)$ and conjugates, giving the displayed coefficient in (F3). The zero mode of $p_L$ was removed. For clarity the estimate for the rest follows the calculation of (F11)–(F12) with **zero** outer derivatives. Now the radial factor before summation is $r R^n\rho^{2(a+l)}$ and the target coefficient after extracting that factor is bounded by
$$
             C^{a+l+1}(1+|\log\rho|)
                         2^{-n} b_n/(n A_n).
$$
For $n\le4(a+l+1)$ the extra polynomial in $n$ is absorbed in the exponential constant from Cauchy estimates. Otherwise the dominant logarithmic branch has $i\ge n/2,\ t\le l$ in the notation there, and the factorial coefficient is $l!(i-l-1)!/i!\le C^{l+1}l!(n+1)^{-l-1}$. The binomial $O((n+1)^{a+l})$, (F5), and $A_j A_k\ge c\sqrt{n+1}$ give the claimed bound. The same frequency counts and geometric summation then prove (G5).

When $\alpha\ne0$, the trace contribution is an error compared with $Q_\alpha$, because
$\|Q_*\|_2\le C_\alpha R^{-2}\|Q_\alpha\|_2$ by the coefficient formulas and the ratio of the prefactors $r/r^{-1}$ adds $r^2$. Therefore take $Q=Q_\alpha$ if $\alpha\ne0$, and $Q=Q_*$ otherwise. For either choice $D_L=\|Q\|_{\mathcal H}\ge e^{4\Psi(L)}$ for large $L$, and the tail above $L^3$ is negligible as in §5 of the preceding proof. For $Q_*$ the extra factor $1/(n A_n)$ on the positive coefficients costs only a fixed power of the total degree $O(L)$, and removing the constant does not affect (F13) except by one. For $Q_\alpha$ one uses the unweighted angular norm identity just proved. With the same choice of $v=Q/D_L$, the argument of (F15)–(F16) gives growth at least $c_r L^{-9}D_L$ of the mixed response. For the pure trace direction (F15) has prefactor $b\tau r^4/(4D_L)$ instead of $2\pi c_0 b r^2/D_L$.

### Keeping the prescribed high subspace

If $\alpha$ is not real, $Q_\alpha$ may have a part odd in $\xi_1$. We must not presume that part lies in the forbidden dual. Instead use
$$
            \widetilde Q=Q-\xi_1\partial_1 Q(0,\xi_2).             \tag{G6}
$$
For an even-in-$\xi_1$ part nothing is changed. For a homogeneous odd-in-$\xi_1$ part $q_o$, which is a two-dimensional harmonic polynomial, use the three-dimensional harmonic
$$
            a q_o(\xi_1,\xi_2)-\xi_1 q_o(a,\xi_2).
$$
It is odd in $a$ and antisymmetric under $a\leftrightarrow\xi_1$. Its normal derivative is exactly (G6) on this part, hence lies in the desired orthogonal test space from (K7).

The subtracted polynomial has uniformly bounded $\|\cdot\|_+$ even with any fixed polynomial multiplier. Indeed $Q_*$ is even in $\xi_1$. For $Q_\alpha$ the derivative in (G6) is a fixed multiple of
$$
 \xi_2\sum_{n\ge2} \frac{(n+1)(n+2)}{A_n}
                          (-1)^{n/2} b_n(\xi_2/2)^n .
$$
Use $1/A_n=\tfrac12\int_0^1 t^n(1-t)^{-1/2}dt$ and apply the two Euler factors to $p_L(t\xi_2/2)-1$ (here $p_L$ denotes the product before constant removal). Estimate (K1) and its derivatives bound the result by a fixed polynomial times $e^{\Psi(|\xi_2|/2)}$, which suffices. The projections onto $\mathcal P_0$ of the test and of $\widetilde Q$ have uniformly bounded coefficients as well, because the angular weight has frequencies at most four and the corrected term has bounded norm. Subtract these projections.

The resulting tests $p$ and controls
$v=(\widetilde Q-\Pi_0\widetilde Q)/D_L$ have bounded norms. The conclusion about the leading response persists. For any change of the control by $B_L/D_L$ where $\|(1+R)^2 B_L\|_+$ is bounded, the error in the part from (G4) is bounded uniformly in $L$ by (F11),(F14),(G5) and angular Cauchy–Schwarz, followed by radial Cauchy–Schwarz. In detail the radial integral is over $R\ge r^{1-\beta}$ and includes the bounded factor $R^{-3}$ against the regularized square weight. The angular norm of $\cos^2\theta\,Q$ controls the unweighted angular norm by (F14), and the remaining powers of cosines are bounded. The $1/D_L$ cancels the norm of $Q$. The other part uses (F16). Subtracting a bounded low test is harmless by fixed-order physical estimates.

## 3. The mixed derivative on the implicit chart

The controls just constructed actually have
$$
                \| f_v\|_{C^j}=O_{j,N,r}(L^{-N})
                              \quad\text{for each fixed }j,N.     \tag{G7}
$$
On $R\le\sqrt L$ the coefficients of $Q$ give a bound by a fixed power of $L$ times $p_L(i(\sqrt L+2)/2)$ in absolute value on a fixed complex neighborhood, using the sign pattern and restoring the constant in $p_L$. This latter value is at most
$\exp[C\sqrt L/\log^\lambda L]$ by the product of hyperbolic cosines and $\sum_j n_j/L_j\le C/\log^\lambda L$. The same type of estimate holds for the correction in (G6), either directly or by Cauchy estimates. Division by $D_L$ then dominates all fixed powers of $L$. On $R>\sqrt L$, (K1) for the normalized polynomials and the factor $e^{-2\Psi}$ in the actual height leave at most a fixed polynomial in $R$ times $e^{-\Psi(R)}$ after any fixed number of physical derivatives. The Kelvin inversion there costs only fixed powers of $R$ at fixed $r$. This gives (G7).

By (G3), $\ell_\epsilon$ in (G1) at zero is fixed, whereas $\ell_t$ and $\ell_{\epsilon t}$ are $O_{N,r}(L^{-N})$ for every $N$. This follows by differentiating the three-row implicit equation, since these finite physical rows have bounded first and second derivatives in some fixed smooth norm at the old material and the fixed inverse may depend on $r$. Apply the chain rule:
$$
  \partial_\epsilon\partial_t\mathcal Q(g)|_0
       =D^2\mathcal Q(0)[h+ f_{\ell_\epsilon},
                              f_v+ f_{\ell_t}]
                     +D\mathcal Q(0)[f_{\ell_{\epsilon t}}].
$$
The terms with two Kelvin-flat controls and those of first variation on a fixed low Kelvin control are bounded after pairing with $L_{p,r}$, uniformly or by a fixed power of $L$. In fact for two flat controls their mixed variation is the sum in (F6), replacing $h$ by the fixed flat height. Apply (F16) to each term using the uniform fixed smooth bounds of the first variations in the coefficient density. The growing norm in (F16) for $v$ is at most $O_r(1+L^6)$. First variations have the same estimate directly.

The contribution with $h$ and $f_{\ell_t}$ has size at most $C_r(1+D_L)|\ell_t|$ by the same Cauchy–Schwarz estimate used after (G6), now before division by $D_L$. This is $o_r(L^{-9}D_L)$ by (G7). The leading response with $h,f_v$ therefore remains unbounded. Scaling the tests and high controls by fixed factors to norm at most one proves (G2).

The implicit chart holds the actual projected pressure value and both first derivatives exactly fixed. The quadratic departure is not removed by these three adjustments since the adjusting heights are flat at the point. No conclusion about a match or an alternative infinite-dimensional calibration follows from this calculation.
