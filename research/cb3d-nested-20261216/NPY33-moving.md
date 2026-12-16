# NPY33-4. A moving channel defeats every uniform narrow-window bound

This is a physical countertest to extending NPY33-2 uniformly over the channels. It uses no hypothetical second wall of an incident total. In the class of legal geometries there cannot be a universal narrow-window suppression of all real-mass tests, even when each window consists of just one power, even allowing constants depending on the fixed bodies.

Take concentric open balls $A,B$ of radii $0<a<b$ centered at the origin and use the same $k>0,m>0,d$ as NPY33-2. Put
\[
 \ell=\left\lfloor\frac{2n k^2}{m^2+k^2}\right\rfloor,\qquad
 Y_\ell(\theta)=\sqrt{\frac{2\ell+1}{4\pi}}P_\ell(d\cdot\theta),
 \qquad v=R_m^n\Gamma^*Y_\ell .
\]
Here the wall density is $Y_\ell(x/b)$ on the outer sphere and the operator is the actual exterior Dirichlet operator of the inner body. For $n$ sufficiently large
\[
             \frac{|\langle v,p\rangle|^2}{\mathcal N(v)^2}
                               \ \ge\ c_{a,b,k,m} n^{3/2}.        \tag{1}
\]
Consequently even a single moving channel of real sign-changing densities behaves differently from any fixed finite-dimensional space. The growth here does not address general nonspherical walls.

## Newton cost without an outgoing approximation

By the angular energy term in the ordinary three-dimensional gradient of a test function,
\[
          \mathcal N(v)\le \frac{\|r v\|_2}{\sqrt{\ell(\ell+1)}} .
\]
This retains the modulation $e^{-ikr}$, which preserves the angular channel. In the radial variable, under multiplication of the radial coefficient by $r$, the operator is $-\partial_r^2+\ell(\ell+1)/r^2$ on $(a,\infty)$ with Dirichlet data. The transformed load is the positive measure $b\delta_b$. Replacing the inner radius by zero gives the free radial operator with regular condition at zero. Its positive-mass resolvent on nonnegative inputs dominates the Dirichlet resolvent on $(a,\infty)$, by the scalar maximum principle with the free nonnegative boundary value at $a$. Positivity on the full interval follows also by testing the form against the negative part, with the regular form condition at zero. The comparison iterates by positivity and zero extension to $r<a$, including the initial point measure by approximation. Hence
\[
 \|r v\|_2\le\|r v_0\|_2,\qquad
                 v_0=(-\Delta_{\mathbb R^3}+m^2)^{-n}\Gamma^*Y_\ell .
\]

For $s=|\xi|$ the free Fourier transform of $v_0$ equals a fixed nonzero normalization times
\[
 (-i)^\ell b^2\,Y_\ell(\xi/s) (s^2+m^2)^{-n} j_\ell(bs).
\]
The angular integral follows from the Legendre expansion of a plane and Rodrigues' formula, with
\[
     j_\ell(z)=\frac{z^\ell}{(2\ell+1)!!}
                       \int_{-1}^1 e^{izt}\,d\mu_\ell(t),
       \quad d\mu_\ell(t)=
        \frac{(1-t^2)^\ell\,dt}{\int_{-1}^1(1-u^2)^\ell\,du}.
\]
In particular $|j_\ell(z)|\le z^\ell/(2\ell+1)!!$ for $z>0$, and one derivative costs a factor at most $\ell/z+1$ relative to this bound. Let
\[
     F(s)=\frac{(bs)^\ell}{(2\ell+1)!!(s^2+m^2)^n}.
\]
Then the radial factor multiplying $Y_\ell$ after dropping constants has modulus at most $F(s)$, and derivative bounded by $((\ell+2n)/s+b)F(s)$. Plancherel on the full Euclidean gradient in $\xi$, including angular energy, yields
\[
        \mathcal N(v)^2\le C\int_0^\infty (1+s^2) F(s)^2\,ds
                                \le C' n^{-1/2} F(k)^2.             \tag{2}
\]
For the final step divide by $F(k)$ and write the logarithm of the ratio as $n$ times
\[
          \frac{\ell}n\log(s/k)-
                          \log\frac{s^2+m^2}{k^2+m^2}.
\]
Its unique maximum is at $s_n=m\sqrt{\ell/(2n-\ell)}=k+O(1/n)$, with value $O(n^{-2})$ and uniformly negative second derivative nearby. A Gaussian majorant there gives $O(n^{-1/2})$. On the remaining compact part the limiting phase is strictly negative. Near zero and infinity the logarithmic slopes are uniformly bounded away from zero with signs respectively positive and negative, giving integrable exponentially small tails by power integration.

## Actual numerator

The prescribed plane has coefficient $\sqrt{4\pi(2\ell+1)}\,i^\ell j_\ell(kr)$ in this normalized angular channel. The scattered component in the same channel is the outgoing radial solution with the opposite value at $a$. For the outgoing solution $h_\ell^{(1)}(z)$ the quotient of its moduli at $kb$ and $ka$ is bounded above by $a/b$. Here is a direct check. The function $\phi(z)=z h_\ell^{(1)}(z)$ satisfies $\phi''+(1-\ell(\ell+1)/z^2)\phi=0$ and is $e^{iz}$ times a polynomial in $1/z$ of degree $\ell$ with leading constant of modulus one, by substitution and the terminating coefficient recurrence. The real function $C(z)=|\phi(z)|^2$ for $z>0$ has finite inverse-power expansion and satisfies
\[
 C'''+4(1-L/z^2)C'+4L z^{-3}C=0,\qquad L=\ell(\ell+1).
\]
The odd inverse powers vanish by the recurrence starting with the coefficient of $z^{-1}$. The even coefficients $C=\sum_{j=0}^\ell c_j z^{-2j}$ satisfy $c_0=1$ and
\[
              c_{j+1}=\frac{2j+1}{2(j+1)}(L-j(j+1))c_j
                \qquad (j<\ell).
\]
Thus $C$ decreases, giving the asserted quotient bound.

The probability measures $\mu_\ell$ above concentrate at zero (their variance is $1/(2\ell+3)$). At $kb$ the relative factor in the integral for $j_\ell$ therefore tends to one, while at $ka$ the envelope relative to that at $kb$ is $(a/b)^\ell$. Hence
\[
 (m^2+k^2)^{-n}|\langle Y_\ell,\Gamma U_A^{+,d}\rangle|
                  \ge c\sqrt{\ell}\,F(k) .
\]
Use the physical identity and the bounded outgoing subtraction from NPY33-2. The unsquared ratio for $p$ is at least $c\sqrt\ell\,n^{1/4}-C$, by (2), proving (1). This is an explicit test with actual positive real mass, regularity at the axis, the three-dimensional measure and the true inner boundary condition.

## Limitation

The argument uses a relative estimate, not an algebraic lower bound for the absolute signal. Indeed $F(k)$ decays faster than any fixed exponential. The two features used simultaneously are that angular purity controls the whole low spectral band to this precision, and that the real incident amplitude at $k$ has the same extremely small scale with an extra angular evaluation factor. Rotations about only one axis do not give invariant zonal channels indexed by $\ell$ on an arbitrary pair of walls. The exact invariant azimuthal channels with nonzero azimuthal order have *zero* pairing with the axial plane. Cancellation to merely polynomial or fixed exponential accuracy therefore cannot transfer the example by approximating an arbitrary wall by a round one. No approximation or finite-mode elimination identifies a pure incident double wall.
