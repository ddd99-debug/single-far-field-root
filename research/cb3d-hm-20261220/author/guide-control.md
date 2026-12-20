# A uniform right inverse on growing Fourier blocks of the mixed edge equation

HM author proof. This is the estimate for nonlinear continuation of the actual mixed solution with incident field (C1). A separate construction in guide-iteration.md uses it in infinitely many steps. No truncation remains in the resulting edge equation.

## 1. Radial base and controls

Use the notation, straightened coordinates and estimates of guide-primal.md. By hm95-radial.md take a real smooth radial graph $f_*$ with a fixed exactly parabolic collar and a fixed $5.5<k<5.6$ for which the radial incidence $P_*=J_0(k\varrho)$ has coefficients
$$
              A_*=0,\qquad \Im(\overline{C_*}D_*)\ne0 .           \tag{C5}
$$
The coordinate radii in that note differ by a fixed positive factor from ours, which multiplies the three coefficients by real nonzero constants. Moreover the derivative of $A$ in each real azimuthal harmonic has both real directions using height velocities supported in any open part of the parabolic radial interval times the circle. Only finitely many such choices will use the individual rank assertion.

Use the two real component functions of $A$ in the fixed real basis $(C_*,D_*)$ of $\mathbb C$ and call the pair $\mathfrak A$. For complex graph perturbations always use the holomorphic extension of these **real** component maps. Concretely complexify the real and imaginary parts of the incident perturbation as well as the real graph. Besides the outgoing map for $A$ the formulas use the conjugate of its value at the conjugated parameters (with conjugation in the physical variables, not the Fourier indices held fixed). This is holomorphic and has the identical estimates. Rotation commutes with the two real component maps. Thus their complexifications commute with real rotations, and the same covariance extends to complex azimuthal shifts of analytic data.

Index Fourier characters by integers, with coefficients obtained by integration against $e^{-in\ell}d\ell/(2\pi)$. For controls supported strictly away from the rim we have
$$
    (D_f A[h])_n=\frac1{2\lambda}\int_D
               h\,q\, Q_{-n}\,\frac{du}{2\pi},                    \tag{C6}
$$
where $q=\partial_\nu U$ and $Q_{-n}$ is the normal derivative of the singular reciprocal test with density $e^{-in\ell}$. This is (E6),(E12) of oblique-edge.md since $J_f^2 U_x(Z_b)_x=q Q_b$. It also follows by Green's formula for the outgoing shape derivative with boundary value $-h q/J_f$: the edge flux is $2\lambda$ times its first coefficient paired with the density and the graph term has the opposite sign. The incident field is held fixed. The identity extends to nearby complex parameters by holomorphy. All uses of (C6) below with a single input column have compact support inside the open graph. The individual supports may approach the rim as the frequency grows.

Define a real synthesis operator $\mathscr R$ from two real trigonometric polynomials to a real height change on the graph. Its column in component $j$ at frequency $m$ has the form
$$
               e^{im\ell}\,h_{j,|m|}(t),\qquad
               t=\sqrt2(1-\varrho).
$$
The two radial functions are real. At the radial base the derivative is rotationally and reflection invariant, so it acts by a real two-by-two matrix at each $|m|$ in the real output basis. For finitely many low modes choose the columns so this matrix is exactly the identity, using (C5) and the individual rank assertion.

## 2. High-mode columns

Use the real functions $g_0,G_1,D_1$ of (H4)–(H7) in rooms-oblique-high.md for $R=1$. On a compact interval inside $0<s<\infty$, write
$$
 \begin{split}
     L(a)&=\int a(s)s g_0(s)\,ds,\qquad
     L'(a)=\int a(s)s D_1(s)\,ds,\\
     B(a)&=\int a(s)s^{7/3}g_0(s)\,ds,\\
     L_1(a)&=\int a(s)s\left[G_1(s)+
                    (\gamma_1-1/\sqrt2)s g_0(s)\right]ds .
 \end{split}                                                      \tag{C7}
$$
The last geometric term comes from (C4) and $\varrho\,|d\varrho|=(1-t/\sqrt2)dt/\sqrt2$. Let $d_j=c_j/(2\sqrt2\lambda)$ for $j=1,2$, with $c_j$ of (C4). Choose real smooth profiles $a,b$ compactly supported in $(1,2)$ satisfying
$$
        d_1 L(a)=1,\qquad L(b)=L'(b)=0,\qquad d_2 B(b)=1 .
$$
Indeed $s g_0,s D_1,s^{7/3}g_0$ are independent. A dependence would by analyticity and (H5) give $sK'_\lambda(s)/K_\lambda(s)=c+d s^{4/3}$ or a constant relation between $1,s^{4/3}$. The first expression substituted into $sY'=s^2+\lambda^2-Y^2$ for this logarithmic derivative is impossible, by the $s^2$ term. Linear independence on the interval gives the required surjectivity on real test functions. Choose also $b_1$ real smooth supported there with $L(b_1)=-L_1(b)$. For $M=|m|$ large put
$$
   h_{1,M}(t)=M^{1/3}a(Mt),\qquad
   h_{2,M}(t)=M^{5/3}\big[b(Mt)+M^{-1} b_1(Mt)\big].               \tag{C8}
$$
Take the low-mode cutoff large enough that all these profiles are strictly within the chosen collar. For each fixed $j$ the $C^j$ norm of either column is bounded by $C_j(1+M)^{j+2}$ with a constant including the finitely many low modes. Both the near-dependence of phases at the rim and the first-order shift of output order are relevant to (C8).

## 3. A uniform bound before angular weights

Write $P_N$ for projection to $|n|\le N$ on component pairs. On all the unweighted $\ell^2$ Fourier blocks consider the matrices
$$
                  P_N D_f\mathfrak A\,\mathscr R P_N.               \tag{C9}
$$
In the real component form, (C6) is used once for the original coefficient with $Q_{-n}$ and once for the conjugate problem with $\overline{Q_n}$ at conjugated parameters. Both have the carrier $e^{-in\ell}$ in the model terms and the same real profiles. Use the split (C4) in both, with a fixed cutoff on the $A$ terms equal to one near zero. Denote the sum of the $C^2$ norms of the two leading coefficients by $a_0$. We will show, for all sufficiently small fixed complex parameter neighborhoods and a suitable fixed low-mode cutoff,
$$
       \|P_N D_f\mathfrak A\,\mathscr R P_N-P_N\|_{\ell^2\to\ell^2}
              \le \tfrac14+C(1+N)^{12}a_0 .                       \tag{C10}
$$
Here the two leading coefficients mean the complex scalar $A$ and its conjugate partner in the complexification. Both are linear combinations of the two components of $\mathfrak A$.

We detail the uniformity of the estimates. For a column with $M=|m|$, on its support in the chosen collar the $L^2(dt\,d\ell)$ norm of the test pressure $Q_{-n}$, after multiplying by $e^{in\ell}$, is bounded together with its first 16 azimuthal derivatives by
$$
                         C(1+|n|+M)^5 .                          \tag{C11}
$$
One may use (H6) and the rotating parameter estimates of rooms-oblique-high.md. Here is also a rough proof. Cut off the leading singular term of (E5) at a fixed collar width in the reference coordinates. Its residual, multiplied by the distance to the edge, has $L^2$ norm $O((1+|n|)^2)$ by the flat principal cancellation and the $O(t)$ metric errors. The inverse for the correction therefore has energy of that order by the angular Poincaré inequality. These estimates apply also to derivatives of the pullback with respect to simultaneous rotation of the graph, using at most 16 extra derivatives and no differentiation of the prescribed character. Indeed rotating the graph and solution and canceling the scalar phase from that character gives exactly those derivatives after the carrier is removed. On an enlarged annulus $t\asymp1/M$ the local boundary estimates on balls of that radius bound the normal derivative of the correction in $L^2$ by at most $C(1+M)^2(1+|n|)^2$. To see the powers, the scaled $H^2$ and trace estimates cost $C M^{1/2}$ times the sum of the local gradient norm, $M$ times the volume norm, and $M^{-1}$ times the residual norm. The latter norm is at most $C M(1+|n|)^2$. Differentiating the coefficients of the rescaled boundary problem gives the same bounds by induction on the rotation derivative, with uniform constants. The cutoff singular part is bounded directly by $C(1+|n|)(1+M)^{\lambda+1}$ even using its pointwise first derivatives. On finitely many low supports replace the annuli by fixed compact patches. This proves (C11). All such bounds apply in the complex ball by the inverse series and the local coercive estimates of guide-primal.md. The model expansion (H7) uses at most the same fixed regularity here, for instance use (H6) through order 30 and graph regularity 100.

The term of (C9) using $q_A$ has each entry bounded by $C(1+N)^7 a_0$ from (C4), (C8), (C11) and Cauchy–Schwarz. This suffices for the second term in (C10). In the remaining matrix the factor $q_{\rm reg}$ has bounded $L^2$ norms with angular derivatives. For the estimate away from the diagonal use 16 angular derivatives. In (C3) one can retain 16 for this $L^2$ assertion: the initial 26 derivatives in strip $H^2$ allow 22 at the first shift and 20 at the second since (C2) uses only two explicit angular derivatives at each shift. The $P_A$ term uses two derivatives of the first coefficient. Alternatively the full $q$ estimate and the subtracted $A$ terms separately use just the first shift for this purpose. Off the collar use ordinary regularity. Integrating by parts 16 times in the azimuth after removing the carriers gives the bound
$$
             C(1+|n|+M)^7(1+|n-m|)^{-16}.                         \tag{C12}
$$
It suffices that (C12) hold for the remaining matrix only. The estimates here for low columns may depend on the finitely many chosen profiles. For high columns all constants are independent of the choice of the low-mode cutoff.

Now take $M$ large and $|n-m|\le M/2$. Use (H7) with $s=Mt$ and $j=|n|-M$, so $|j|=|n-m|$. For $q_{\rm reg}$ use (C4). For a column of the first type, after removing the input and output characters the leading density integrated in $t$ is $C(\ell)$ by (C7). For a column of the second type it is $D(\ell)$. To check this, the term from $C$ in the second column is
$$
 d_1 C(\ell)\left[
    M^{4/3}L(b)+M^{1/3}\{L_1(b)+L(b_1)+jL'(b)\}\right]=0 ,
$$
while the order-one term from the second power of $q_{\rm reg}$ is $d_2 D B(b)=D$. In particular the loss of one power of $M$ from shifting the **output** order cannot be overlooked.

After the $t$ integration both errors have $C^6$ norm in $\ell$ bounded by
$$
                          C M^{-1/6}(1+j^2).                       \tag{C13}
$$
Indeed a second relative power in the $C$ term gives $O(M^{4/3-2}(1+j^2))$, a first relative power in the $D$ term gives $O(M^{-1}(1+|j|))$, and the $r^{5/2}$ wall remainder instead of $r^{7/3}$ costs $O(M^{-1/6})$ by Cauchy–Schwarz on $1<s<2$. In the first column the omitted orders cost $O((1+j^2)/M)$ or smaller. These estimates use (H7) with the carrier removed. Fourier integration of (C13) gives an entry bound $C M^{-1/6}(1+|n-m|)^{-4}$. Both real component formulas have these same bounds, with the real basis change a fixed bounded matrix.

On all high columns the leading operator is thus multiplication by the matrix with columns $C,D$ in the real output basis, complexified as above. It is uniformly close to the identity by (C5) and the small parameter ball. The portions of its matrix omitted outside $|n-m|\le M/2$ are small by six derivatives of its coefficients. The errors there from (C12) are bounded by $C(1+|n-m|)^{-9}$ since $|n|+M\le5|n-m|$ there. Summing absolute rows and columns bounds the operator norms of all these errors by a number tending to zero as the low-mode cutoff increases. Choose the cutoff first. The remaining low columns give exactly the identity at the reference. In the regular part they are continuous there as $\ell^2$ columns by (C12) and continuity of each entry. Shrink the complex neighborhood after fixing these columns. These choices prove (C10) by the row and column estimate, independently of $N$.

## 4. Complex shifts without loss in the inverse

For a trigonometric polynomial $y$ let $S_\tau y(\ell)=y(\ell+i\tau)$ and write
$$
        |y|_\sigma=\sup_{|\tau|\le\sigma}\|S_\tau y\|_{L^2_\ell}.
$$
Use the same definition with the $C^{100}$ norm for a graph displacement on the whole disk, continuing in the azimuth, denoted by $[h]_\sigma$. The norm for the incident perturbation uses $C^2$ on a fixed larger disk. Analytic data on a wider strip suffice in each step. The synthesis operator commutes with rotations. For rotated real data the chain rule for that action gives exact conjugacy of (C9) by the rotation matrices. Holomorphic continuation therefore gives the same conjugacy for $S_\tau$ as long as all translated data stay in the complex parameter ball. For the complexification of the conjugate partner it is important to continue **both real components**, as in §1. Complex shifts of ordinary complex conjugation alone would have the wrong sign.

Suppose (C10) has right side at most $1/2$ throughout the strip. Then (C9) is invertible on the finite block, and the inverse sends $P_N y$ to a pair of polynomials of norm at most $2|P_N y|_\sigma$. This follows by conjugating the inverse separately for each shift. Real right sides give real controls by conjugation symmetry. The resulting height has
$$
       [\mathscr R (P_N D_f\mathfrak A\,\mathscr R P_N)^{-1}P_N y]_\sigma
                         \le C(1+N)^{104}|P_N y|_\sigma .          \tag{C14}
$$
Indeed each differentiated column in (C8) costs $C(1+N)^{102}$ through order 100. Cauchy–Schwarz or a sum of $2N+1$ columns suffices. At order $p$ one may use exponent $p+4$. The cutoff and low controls are fixed. Every output is supported away from both endpoints of the radial collar at this finite step, although no uniform positive distance to the rim is assumed. Restriction to $J$-even data is allowed since the columns use the same radial factors for conjugate characters and the mixed problem respects the reflection in $y$.

The smallness required in (C10) concerns the actual current $A$, multiplied by a polynomial in $N$. It does not assert that a fixed graph with a nonzero first edge term has a bounded inverse on all orders. The analytic iteration uses a different bound at each step.
