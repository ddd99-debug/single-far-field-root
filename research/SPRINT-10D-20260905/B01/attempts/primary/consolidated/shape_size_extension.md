# Quantitative size of the compatible first displacement

This is an author-derived exact extension of the C7/C8 linearized analysis. It is a lower bound on a derivative, not an upper bound on a nonlinear branch interval and not a terminal scattering conclusion.

# lemma lem:two-row-singular-bound

## statement

Keep the exact $a,b,\rho,W,\mathcal A_v,f_v^0,f_v^1$ of C7. For $v\in J=[5.8658,5.8660]$ let $F(v)$ be the two-by-two real matrix whose rows are the degree40 and degree41 coefficients of $(f_v^0,f_v^1)$. Let $C(v)$ be the two-row operator formed from the same rows of $\mathcal A_vW^{-1}$, acting on unweighted Legendre coefficients. Then

\[
 a^2>49/100,\qquad \sigma_{\min}(F(v))>15/1000,
 \qquad \|C(v)\|<14\cdot10^{-17}.
\tag{46}
\]

## proof

The calculation is performed by the accompanying complete integer-interval program `shape_size_certificate.py`, with every endpoint an integer divided by $10^{200}$. Its arithmetic, trigonometric remainders, spherical Bessel formulas and fixed annular constants are the same as those fully justified in C7. It retains the entire amplitude interval J, not a rounded candidate root or phase.

Only the new two-row operations are needed. Build the full interval matrix from(20)--(22), then take rows40 and41 of its forcing matrix and of its shape matrix after dividing column j by $W_j$. The original shape matrix has bandwidth6, so these two rows have no nonzero entries beyond column47. All columns through68 are included. The finite Jacobi multiplication matrix has size72; its degree-three products and their relevant intermediate indices are strictly below that truncation boundary. Thus these are complete infinite-operator rows. Likewise the forcing multiplication by $P_3$ involves only finitely many degrees through44 here.

Interval arithmetic encloses the determinant of F in an interval with positive lower endpoint greater than0.00085778, and its Frobenius norm has upper endpoint less than0.056467. More precisely the program forms

\[
 s=\frac{\inf|\det F|}{\sup\|F\|_F}>0.0151909.
\]

For any real two-by-two matrix the singular values obey $\sigma_{\min}\sigma_{\max}=|\det F|$ and $\sigma_{\max}\leq\|F\|_F$. Thus $\sigma_{\min}\geq s>0.015$. The Frobenius enclosure for C is less than $1.317965\cdot10^{-16}<14\cdot10^{-17}$. Its operator norm is at most that enclosure. The program also directly certifies $a^2>49/100$ and the resulting lower-bound expression exceeds $5\cdot10^{13}$. Every displayed strict rational bound is an asserted integer comparison in the source, not a floating-point assertion. No uncomputed tail occurs in(46).

# lemma lem:opposite-large-normal-speeds

## statement

At wavenumber1, any real axisymmetric inner displacement solving the complete first-order equations in the preceding lemma also satisfies

\[
 \left|\int_{-1}^{1}h_a(\mu)\,\frac{d\mu}{2}\right|<2\cdot10^6,
 \quad \int_{-1}^{1}|h_a(\mu)|\,\frac{d\mu}{2}>1.09375\cdot10^{12},
\]
\[
 \max h_a>5\cdot10^{11},\qquad \min h_a<-5\cdot10^{11}.
\tag{48}
\]

## proof

Write $C h=\int K(\mu)h(\mu)d\mu/2$, where the two-component vector polynomial K has Legendre coefficients given by C. The highest degree is47. Since $|P_j(\mu)|\leq1$ on the real interval, Cauchy-Schwarz gives

\[
 \|K(\mu)\|_{\mathbb R^2}
 \leq\|C\|_F\left(\sum_{j=0}^{47}(2j+1)\right)^{1/2}
 =48\|C\|_F<48\cdot14\cdot10^{-17}.
\]

The same two-row equation and forcing singular-value bound therefore imply

\[
 \|h_a\|_{L^1(d\mu/2)}>
 \frac{(49/100)(15/1000)}{48\cdot14\cdot10^{-17}}
 =1.09375\cdot10^{12}.
\]

For the mean bound use the exact C8 chart, included in full before this extension. If $\mathcal A_v z=F_v e$ with $\|e\|=1$, its low coefficients are $z_{\rm lo}=\widehat Z_v e$ and $\|\widehat Z_v\|_F<2\cdot10^6$ throughout J. In the physical displacement equation take $z=c_a W^{-1}h_a$, where $c_a=-a^{-2}$. Since $W_0=1$ and $\psi_0=1$, the mean of h_a is $-a^2 z_0$. The bound $a<1$ then gives its absolute value less than $2\cdot10^6$.

The integrals of the positive and negative parts of h_a each equal one half of its L1 norm plus or minus its mean. Each is consequently greater than $(1.09375\cdot10^{12}-2\cdot10^6)/2>5\cdot10^{11}$. The measure $d\mu/2$ has total mass one, so the maximum of each part exceeds the same bound. This proves(48).

# theorem thm:large-compatible-inner-derivative

## statement

Fix the original $k>0$ and $d\in S^2$. For any $v\in J$, any complex phase $\gamma$ of modulus one, and the corresponding exact degree0/3 seed, suppose real smooth first radial displacements $h_a,h_b$ and an outgoing first field correction solve both complete first-order Dirichlet equations for incident derivative $p_d-\gamma q_{0,v}(kx)$. Then

\[
 \left(\frac1{4\pi}\int_{S^2}|h_a(\omega)|^2\,d\omega\right)^{1/2}
 > \frac{5\cdot10^{13}}{k}.
\tag{47}
\]

Moreover the normalized spherical mean has absolute value less than $2\cdot10^6/k$, while

\[
 \max_{S^2} h_a>5\cdot10^{11}/k,
 \qquad \min_{S^2} h_a<-5\cdot10^{11}/k.
\tag{49}
\]

In particular, the compatible C7/C8 displacements and the first derivatives of any actual family with those jets have both positive and negative normal speeds of this size. These inequalities are about the derivative at the seed only. They neither exclude nonlinear bending of the family nor bound its total continuation interval without additional hypotheses.

## proof

First work at k=1 and with axisymmetric displacements. Write $\gamma=c+is$, $c^2+s^2=1$. The necessary exact weighted shape equation is

\[
 \mathcal A_vW^{-1}h_a=c_a^{-1}(c f_v^0+s f_v^1),
 \qquad c_a=-a^{-2}.
\]

Here the unweighted displacement coefficients are taken in the orthonormal basis $\psi_\ell=\sqrt{2\ell+1}P_\ell$ for measure $d\mu/2$. Projecting onto the two complete rows in(46), and using the unit norm of $(c,s)$, gives

\[
 \|C(v)\|\,\|h_a\|_{L^2(d\mu/2)}
 \geq a^2\|F(v)(c,s)^t\|
 \geq a^2\sigma_{\min}(F(v)).
\]

Consequently

\[
 \|h_a\|_{L^2(d\mu/2)}>
 \frac{(49/100)(15/1000)}{14\cdot10^{-17}}
 =5.25\cdot10^{13}>5\cdot10^{13}.
\]

The preceding lemma also gives the mean and two sign bounds for an axisymmetric solution. For a nonaxisymmetric candidate, average the complete first-order equations over rotations fixing d. The seed, incident plane, spherical propagation and derivative factors are invariant under these rotations, so the averaged real displacements and outgoing field still satisfy the same equations. This averaging is an orthogonal projection in normalized $L^2(S^2)$ and cannot increase the norm. It preserves the mean, and the maximum of the original function is at least that of its average, while the minimum is at most that of its average. The bounds on the averaged inner displacement therefore give all the same bounds on the original one.

Finally, under $y=kx$ the normalized displacement is $\widetilde h_a=k h_a$, since the physical radial derivative has the factor k. The coefficient-one plane derivative becomes exactly $e^{iy\cdot d}$ and the outgoing condition transforms as before. Apply the k=1 bound to $\widetilde h_a$ and divide by k. No step uses a finite-mode approximation to the physical equations.
