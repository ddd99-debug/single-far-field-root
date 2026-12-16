# NKT48-5. The sharp cost of a prescribed complete angular response from a local translation

Suppose a strict pair matches for the actual unit plane, or for that plane plus a smooth entire Herglotz correction. Here $u$ is the **true** total field in the shell with its zero extension, $a(\theta)$ the common nonzero outgoing amplitude, with the convention $s(x)=e^{ik|x|}a(\hat x)/|x|+O(|x|^{-2})$. For a movement measure $\eta$ on $|h|\le\epsilon$ the displaced compact state is $w=\eta*u$. The displaced outgoing amplitude of either body in the linear combination is exactly $\hat\eta(k\theta)a(\theta)$, by translating each whole pressure and its field. No change of frequency occurs.

Fix a nonzero polynomial $p_0$ on $S^2$, with $p_0(d)=0$. Its highest nonzero spherical harmonic degree is $m\ge1$, with projection $\pi_m p_0$. Let $\mathcal I_\epsilon(p_0)$ be the infimum of $\|\nabla w\|^2$ over finite complex Borel measures $\eta$ on the displacement ball subject to
\[
                   \hat\eta(k\theta)a(\theta)=p_0(\theta)a(\theta)
                         \qquad\text{on the entire sphere}.          \tag{1}
\]
In particular the coefficient of the plane vanishes. The nonzero analytic amplitude makes (1) equivalent to $\hat\eta(k\theta)=p_0(\theta)$, without dividing at its zeros. If $\mathcal P_m$ denotes homogeneous degree-$m$ polynomials restricted to the sphere, then
\[
 \lim_{\epsilon\downarrow0}\epsilon^{2m-1}\mathcal I_\epsilon(p_0)=
 \frac{2}{2m-1}\,
   \min_{\substack{b\in\mathcal P_m\\
             \pi_m b=(2m-1)!!\,\pi_m p_0/(2(-ik)^m)}}
           \sum_{D=A,B}\int_{\Gamma_D}|q_D|^2 |b(n_D)|^2\,dS .       \tag{2}
\]
The minimum is positive by the same actual open normal cone as in NKT48-1. The lower-degree polynomial terms in $b$ are optimized in the pressure metric. They cannot simply be dropped by spherical orthogonality. For $p_0(\theta)=ik(d-\theta)\cdot a_0$ the right side is exactly $T(a_0)$ of NKT48-2.

## 1. Lower bound

Take any sequence with bounded rescaled cost, and apply NKT48-4 to $w'=\epsilon^{m-1/2}w$ with a harmless fixed norm bound. In the corresponding limit (3) there take the angular degree $m$ of the Taylor expansion of the multiplier at $k\theta$. Each lower-degree term is killed. The tail after degree $m$, scaled with $w'$, is $O(\epsilon^{m+1/2})$ by NKT48-1. Thus
\[
                \pi_m M_m=\frac{m!}{(-ik)^m}\pi_m p_0 .
\]
The leading coefficient of $P_{m-1}$ is $(2m-2)!/[2^{m-1}((m-1)!)^2]$, so the coefficient formula in NKT48-4 gives exactly the constraint on $b_{m-1}$ in (2). Keeping just that Legendre order in the nonnegative sum proves the lower bound.

## 2. Upper bound with (1) exact before any limit

Choose a minimizing polynomial $b$. Use the single-order construction in NKT48-4 §2 with $\ell=m-1$ and this $b$. Before taking $\epsilon$ small, fix one smooth radial approximation in that construction. The displacement density $\mu$ is a constant-coefficient homogeneous order-$m$ derivative, with coefficients proportional to $b$, of a smooth radial function supported inside the unit ball. Its Fourier transform has the form of a common scalar radial factor times $b(\xi)$ interpreted homogeneously. Rescale the main term of the measure (4) there by $\epsilon^{-(m-1/2)}$. Its action on $k\theta$ is therefore
\[
                       \epsilon^{-m}\hat\mu(\epsilon k\theta)
                            =c_{\mu,\epsilon}\, b(\theta)
\]
with the scalar converging to a nonzero limit. For the sequence of smooth approximations that limit tends to $2(-ik)^m/(2m-1)!!$. To see this directly, lower moments of $\mu$ vanish through degree $m-1$ and its normal tail primitive tends in $L^2$ to $b(n)P_{m-1}(t)$. Its $m$th moment is $m\int t^{m-1}K_\mu(n,t)dt$, so Taylor expansion gives the indicated constant by Legendre orthogonality. In particular for good approximations and small $\epsilon$ multiply by a scalar that makes the degree-$m$ part exactly $\pi_m p_0$. The scalar tends to one in the successive limits. The mass correction at zero in NKT48-4 is omitted at this step.

The remaining target is now a fixed polynomial of degree $<m$. Any fixed homogeneous term of degree $j<m$ is obtained by the same smooth radial derivative construction of order $j$, divided by the exact nonzero scalar at radius $k$. The constant term can use $\delta_0$. Their costs in gradient norm are $O_j(\epsilon^{1/2-j})$ for $j\ge1$ and bounded for $j=0$, by (4) of NKT48-4 and its proof or by the same zero-mass gradient estimate. These contributions therefore vanish after rescaling the norm by $\epsilon^{m-1/2}$. The combined measure satisfies (1) exactly and hence automatically has $c=0$. The strong profile recovery in that note, first as $\epsilon\to0$ for fixed smooth approximation and then as the radial approximation improves, proves the upper bound in (2). All measures used for a fixed $\epsilon$ are actual finite measures.

## 3. The unremoved incident part

At the pure experiment the entire incident field of the movement combination is identically zero by $p_0(d)=0$. Its middle-shell values, the outgoing exterior field, and the cost in (2) use the original pair. With correction $h$ as in R998 the same far constraint requires exactly the additional entire input
\[
              \int_{S^2} e^{ik\theta\cdot x}p_0(\theta)h(\theta)\,d\theta .
\]
It is nonzero for every such nonzero polynomial by Fourier uniqueness, since the smooth correction is nonzero on an open set. In fact no finite translation measure can annihilate that full incidence and leave any nonzero outgoing amplitude: its entire Fourier transform restricted to the sphere would vanish on that open set, hence everywhere. This last assertion concerns the translation operation, not independent arbitrary rotations. Thus (2) survives the mixed countertest exactly as an **output** cost. The extra full incident annihilation is real additional information, but at a pure match it holds for these same explicitly available measures without creating a mismatch in (2).
