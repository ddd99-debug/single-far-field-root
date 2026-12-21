# Which buried velocities produce the transverse residual after the exposed minimum?

## NT1. Actual angular profiles

Use NS1–NS6 and the same protected collar and complete doublet. Allow a fixed arbitrary nonzero smooth real profile $L(x,\sigma)$ supported on a compact subinterval of $1<x<2$, even under the reflection $J$. Impose the finite radial moment conditions of RX2 and NS3 at **each** $\sigma$. Set $F(x,\sigma)=-xL(x,\sigma)$. Such profiles include infinite-dimensional angular families. We consider the calculation of $S$ itself, without needing estimates for the simultaneous losses other than (MV.2).

Put $y=\log x$, and use the transform in NS3 in this variable. Define a real linear map $\mathcal T$ by
$$
 \begin{split}
     \widehat{x^{-2}\mathcal T F}(z,\sigma)&=
             m(z) D_z \widehat F(z,\sigma),\\
                D_z H&=(z-2)\omega' H-6\omega\,\partial_\sigma H,\\
                m(z)&=\frac{\sin(\pi z)}
                            {6(z+1)\sin(3\pi z/2)} .
 \end{split}                                                       \tag{NT.1}
$$
The moment cancellations give ordinary inversion also on the imaginary line by removability. The natural line for the physical face norm will be $\Re z=-5/2$.

**Theorem NT.** Every such fixed $F$ gives a sequence as in NS1 with the signed expansion
$$
       S(P_{\eta x,\sigma})
               =-t\eta^3 \frac{\mathcal T F(x,\sigma)}{|G(\sigma)|}
                                     +o(t\eta^3)                   \tag{NT.2}
$$
on compact $x$ intervals and with the global $L^2$ error $o(t\eta^{7/2})$ of (NS.13). The map $\mathcal T$ is injective, and on every interval $I$ between consecutive zeros of $\omega$ its image satisfies the real constraints
$$
           \int_I |\omega(\sigma)|^{-1/3}
             (\mathcal T F)\left(R|\omega(\sigma)|^{-1/6},\sigma\right)
                  \,d\sigma=0 \qquad (R>0).                       \tag{NT.3}
$$
In particular the transverse residual has both signs for every fixed nonzero profile, including profiles coupled in angle and radius. For the actual finite paths (NS.14) holds with $c_L=\|\mathcal T F/|G|\|_{L^2(dx\,d\sigma)}^2>0$. All constants controlling the error and the initial choice of room may depend on the fixed profile. No statement of uniform approximation for arbitrarily varying profiles as $\eta\to0$ is made.

There is a quantitative estimate in the physical face weight. With $P_F$ the harmonic solution of NS2 applied to $F(\cdot,\sigma)$ for each $\sigma$ separately, it reads
$$
     \|\mathcal T F\|_{L^2(dx\,d\sigma)}
       \ \ge c\,
       \left\|e^{5y/2} P_F(e^y,\pi/2,\sigma)
                         \right\|_{H^{-1}(\mathbb R_y;L^2_\sigma)} . \tag{NT.4}
$$
The order $-1$ here is sharp even under the finitely many moment constraints. In particular the same bound with the $L^2$ norm on the right is false. The estimate concerns the leading transfer after taking the normal minimum. It does not estimate a motion by a loss in the original graph norms.

## NT2. Passage to the actual physical path

For the profile motions $h_\eta(r,\sigma)=L(r/\eta,\sigma)$ the proof of (RX.4) still applies. In the boundary formulas impose the same moments pointwise in $\sigma$ before integrating or differentiating in $\sigma$. In a pairing with a singular test, all fixed derivatives of the output needed for the estimate are bounded by the same argument with extra derivatives of the fixed smooth profile. More explicitly, angular integrations by parts can differentiate the profile at most the finite number of times used on the fixed list. Its derivatives satisfy every imposed radial moment. The cost of any fixed angular derivatives of the chart through one spatial derivative remains $O(\eta^{-1})$. This also gives (RX.12) by the same two pulled differentiations. Apply RX5 through reentrant restoration, with (RV) for the projected trial at each step. The choice of the graph norms to protect may be enlarged in advance. The argument uses no infinitely precise tail bound on a finite passage configuration.

The model sector equations are solved pointwise in $\sigma$. Use $P_F,J_F,R_F,W_F$ of NS2–NS3 in this sense. Introduce $R^0_F$ with $\Delta_z R^0_F=-P_F$ and **zero** values on both sides, where $\Delta_z$ here denotes the transverse Cartesian Laplacian of NS2. Its Mellin formula follows from the angular equation in NS3,
$$
      \widehat{x^{-2}R^0_F}(z,\phi,\sigma)=
                     -\frac{A_z(\phi)-A_{z+2}(\phi)}{4(z+1)}
                                          \widehat F(z,\sigma).
$$
All contour and decay bounds in NS3 apply after any fixed number of angular derivatives. The order-one term of the physical derivative approximation is $\eta G P_F$. At order three replace the braced expression in (NS.5) by
$$
       GJ_F+(\mathcal L G)R_F+
               2G'\partial_\sigma R^0_F+G\partial_\sigma^2 R^0_F.
$$
Indeed the prescribed wall data at order three still involve only $(\mathcal L G)F$, while the angular part of the operator in (NS.4) acts on the whole product $G P_F$. The last two terms account exactly for the product rule and have zero boundary values. The error proof in NS4–NS6 uses only the displayed profile bounds, the same chart energy controls and fixed finite derivatives. In the imaginary product of NS5 we obtain the extra term $2\omega\partial_\sigma R^0_F$. Thus
$$
          \mathcal T F=\left[
               \omega' W_F+2\omega\,\partial_\sigma R^0_F
                             \right]_{\phi=\pi/2}.
$$
Using
$$
       A_z(\pi/2)-A_{z+2}(\pi/2)
                     =\frac{2\sin(\pi z)}{\sin(3\pi z/2)}
$$
in (NS.7) gives (NT.1) and (NT.2), including (NS.13) in the stated form. The leading real sign and the normalization by $|G|$ are unchanged. For any fixed finite list one can use the same starting sequence by taking the common finite moment list and the strictest finite orders. The nonlinear reentrant restorations are performed on each path.


## NT3. Constraint, sign and weighted inverse estimate

Define $U$ by $\widehat U=m(z)\widehat F$. By NS3 the moment assumptions give decay $O(\min(x^{12},x^{-12}))$ with the needed derivatives. Then
$$
       \mathcal T F=x^2\left[\omega'(x\partial_x-2)
                                       -6\omega\partial_\sigma\right]U .
$$
On a fixed interval $I$ put $w=|\omega|$ and change radial variable to $R=x w^{1/6}$. For $V(R,\sigma)=w^{1/3}U(Rw^{-1/6},\sigma)$ the expression becomes
$$
       (\mathcal T F)(Rw^{-1/6},\sigma)
                =-6\,\operatorname{sgn}(\omega)\,
                                R^2w^{1/3}\partial_\sigma V(R,\sigma).
                                                                    \tag{NT.5}
$$
The derivative on the right holds $R$ fixed. This follows by differentiating $x=Rw^{-1/6}$ and using $w'/w=\omega'/\omega$. At either endpoint of $I$ the function $V$ tends to zero for every $R>0$. Integrating (NT.5) proves (NT.3).

This constraint also has a bounded form in the physical norm. For $T\in L^2(dx\,d\sigma)$ the map
$$
     T\ \longmapsto\
       \int_I w^{-1/3}\,T(Rw^{-1/6},\sigma)\,d\sigma
$$
is bounded into $L^2(dR)$. Indeed use Cauchy–Schwarz in $\sigma$ with density $w^{-1/6}$ on the squared $T$, leaving the integrable density $w^{-1/2}$ on the other factor by the simple zeros. The first density is exactly the Jacobian from $dx$. This map is onto, since $T(x,\sigma)=h(xw^{1/6})\chi(\sigma)$ for an interior cutoff with $\int_I w^{-1/3}\chi=1$ gives a bounded right inverse. With reflection parity one can prescribe it on one interval and reflect to its partner. Thus the constraint excludes even norm approximation to arbitrary targets by these leading transfers.

Using $dx=w^{-1/6}dR$, (NT.5) gives on this interval
$$
 \begin{split}
     \int |\mathcal T F|^2\,dx\,d\sigma
            &=36\int R^4 w^{1/2}|\partial_\sigma V|^2\,dR\,d\sigma,\\
     \int |x^2 U|^2\,dx\,d\sigma
            &=\int R^4 w^{-3/2}|V|^2\,dR\,d\sigma .
 \end{split}
$$
The latter is bounded by a fixed constant times the former. In fact $w$ is comparable to distance $h$ to the nearer endpoint. Integrate by parts on each half-interval in that distance. The endpoint term at zero vanishes by the established decay of $V$, and the one at the midpoint is nonpositive. Thus
$$
        \int h^{-3/2}|V|^2\,dh
                   \le 4\int h^{-1/2}|V|\,|\partial_h V|\,dh
                   \le 4\left(\int h^{-3/2}|V|^2\,dh\right)^{1/2}
                         \left(\int h^{1/2}|\partial_h V|^2\,dh\right)^{1/2}.
$$
Summing gives $\|\mathcal T F\|_2\ge c\|x^2 U\|_2$.

Now use Plancherel on $\Re z=-5/2$. This is the line for $x^2 U$ in $dx$, since $x^4dx=e^{5y}dy$. Neither $m(z)$ nor $A_z(\pi/2)$ has poles or zeros there. On that line
$$
       |m(z)|\asymp
         \frac{|A_z(\pi/2)|}{1+|\Im z|}
              \asymp \frac{e^{-\pi|\Im z|/2}}{1+|\Im z|} .         \tag{NT.6}
$$
This is immediate from the trigonometric formulas at large imaginary part and compactness for the remaining frequencies. By the transform formula for $P_F$, this proves (NT.4), and shows that $\mathcal T F=0$ forces $F=0$. When $F\ne0$, (NT.3) gives both signs along some curve of constant $R>0$, since $\mathcal T F$ is continuous on the open intervals and nonzero somewhere there. These signs occur at finite interior values of $x,\sigma$. Thus (NT.2) and its global error give the stated actual physical signs and squared norm.

## NT4. Sharpness under finite radial moment cancellation

Choose an interval $I$ as above and a nonzero real smooth cutoff $\chi$ supported in a sufficiently small interior subinterval of $I$. On this support $0<w_-\le w\le w_+$, with $w_+/w_-<2^6$. Choose a nonzero real smooth $f(y)$ supported on a compact interval on which
$$
               w_+^{1/6}<e^y<2w_-^{1/6}.
$$
Impose on $f(\log x)$ every radial moment required of $F$, including all lower logarithmic degrees at each required power. Those are finite homogeneous conditions on $f$ and do not force zero. Put
$$
           f_n=(\partial_y+5/2)^n f,\qquad
           F_n(x,\sigma)=\chi(\sigma)\,
                           f_n(\log(xw^{1/6})) .
$$
Use zero outside the cutoff interval and make a reflected copy on the opposite interval for the required parity. Differentiation in $y$ preserves each full list of moments by integration by parts. Dilation in $x$ preserves the same lists by the binomial expansion of each shifted logarithm. Hence these are all allowed profiles with support inside $1<x<2$. The $f_n$ are nonzero by compact support and the constant-coefficient ordinary differential equation.

Their transforms on $I$ satisfy
$$
 \begin{split}
    \widehat F_n&=(z+5/2)^n\widehat f(z)\,w^{z/6}\chi,\\
    D_z\widehat F_n
       &=(z+5/2)^n\widehat f(z)\,w^{z/6}
                                      (-2\omega'\chi-6\omega\chi').
 \end{split}
$$
Here $\widehat f(z)=\int e^{-zy}f(y)dy$. The growing $z$ term has canceled. For $\Re z=-5/2$, the two angular factors have fixed norms independent of $\Im z$, using compact support away from the endpoints. Thus if the norm on the right of (NT.4) is replaced by $H^{-s}$ for $s<1$, the squared ratio of left to right is bounded by a constant times the average of $(1+|\xi|)^{-2(1-s)}$ against the probability density proportional to
$$
  (1+\xi^2)^{-s}|\xi|^{2n}
       |A_{-5/2+i\xi}(\pi/2)\widehat f(-5/2+i\xi)|^2\,d\xi .
$$
This follows from (NT.1), (NT.6) and Plancherel. These finite positive densities after normalization escape every bounded frequency interval. Indeed the fixed density without $|\xi|^{2n}$ has positive integral on any nonempty interval further out by analyticity and nonvanishing of $\widehat f$ as a function. Comparing powers gives the assertion. The average tends to zero. This proves sharpness.

Every finite $n$ can be realized separately by NT2, and a diagonal choice can make its scaled approximation errors as small as prescribed compared with its own positive leading constants. The result does not identify a single summable path on one fixed room. In particular the signed constraint is a constraint on the leading thin-annulus calculation, without an assertion of an exact identity for arbitrary motions on a finite geometry.

## NT5. Comparison with the true unshifted objective

For the allowed profiles one can achieve **arbitrarily small** ratios
$$
             \frac{\Phi(\tau)}{\eta^4\,\Phi(0)}
$$
along a diagonal of actual finite members. Here $0,\tau$ denote the unshifted and the stationary *exposed* heights for the same retuned buried motion, both requiring actual nonlinear evaluation. Each term is positive. One can also achieve arbitrarily large ratios. In both assertions the individual profiles are fixed before taking the small-scale limit for them. The finite moment list can be enlarged arbitrarily before the argument.

To prove this, write $N_F(x,\sigma)$ for the profile $N_0$ of (RX.6) separately at each $\sigma$, so the Mellin multiplier is $1/\cos(\pi z/2)$. The first estimate of (RX.9) and the Taylor estimate of RX5 remain valid with $G_i N_F$ and give at unshifted exposed height
$$
                \Phi(0)=(\kappa_F+o(1))t^2\eta^3,\qquad
         \kappa_F=\|\,|G|N_F\|_{L^2(dx\,d\sigma)}^2>0.             \tag{NT.7}
$$
Indeed the derivative data (RX.10) are now multiplied by the profile at the given angle. The separated harmonic solution in the profile construction acts only in the two transverse variables. Angular derivatives of this solution obey the same decay estimates by the imposed moments for angular derivatives of the input. Thus the energy error estimate of RX4, including the impedance error and the remote terms, has the same orders. The trace restriction uses the same fixed $L^2$ estimate in (RA.4), and taking the squared norm is the scaling and area computation in (RX.8) before separating the angular integral. This proves (NT.7) also when the angular and radial parts do not separate. By (MV.2) and (NT.2), for each fixed profile the indicated ratio is bounded above and below by fixed positive multiples of
$$
                   \frac{\|\mathcal T F\|_2^2}{\|N_F\|_2^2}         \tag{NT.8}
$$
as $\eta\to0$. The multiples can be taken common in a diagonal sequence. Indeed they use only the fixed positive upper and lower bounds for $|G|$, the uniform estimates of MV for the selected sequence, and the relative errors taken below one half on each fixed profile.

For large (NT.8) use a fixed nonzero radial profile satisfying the moments times $\cos(n\sigma/b)$. Then $\|N_F\|_2$ stays fixed for positive integers $n$. In (NT.1) the differentiated term has norm bounded below by a positive constant times $n$ for all large $n$ since $\int\omega^2\sin^2(n\sigma/b)d\sigma\to\frac12\int\omega^2d\sigma>0$ by integration by parts. The other term stays bounded.

For small (NT.8) use the coupled profiles of NT4 with a particular choice of $f$. We need the two different integration lines $-5/2$ and $-1/2$, due to the two fewer powers of $x$ in the unshifted objective. We can impose in addition
$$
         |\widehat f(-5/2+i\xi)|
               \le C|\widehat f(-1/2+i\xi)|,\qquad |\xi|\ge1 .    \tag{NT.9}
$$
Here is a direct construction on the prescribed log interval. Choose positive numbers $a_j$ with sum smaller than the interval length and $a_j<1/10$. Take the infinite convolution of the real probability densities
$$
         \frac{e^{-u/a_j}}{a_j(1-e^{-1})}
                           \mathbf 1_{[0,a_j]}(u)
$$
and translate strictly into the interval. This is a compactly supported probability measure by convergence of the sum of independent bounded variables. Its transform is the translation factor times the product of
$$
                  \frac{1-e^{-(1+a_j z)}}{(1-e^{-1})(1+a_j z)} .
$$
The measure has a smooth density since on the imaginary line each fixed finite collection of factors gives decay by the corresponding number of powers and all others have modulus at most one. Fourier inversion gives every derivative. On the whole strip between the two desired lines, $\Re(1+a_jz)>1/2$ and the logarithmic derivative of the factor has size at most $C a_j$. Thus each factor has modulus ratio at most $\exp(C' a_j)$ on the two lines at the same imaginary part, so their product satisfies (NT.9). Translation only changes the constant. Finally impose the finite moments by applying the polynomial in $\partial_y$ with real roots at the transform points of the moments, each with multiplicity exceeding its highest logarithmic degree. This derivative preserves support and smoothness, cannot kill the nonzero density identically, and preserves (NT.9) since the resulting ratio of polynomials is bounded for $|\xi|\ge1$. Take this function for $f$.

In the numerator of (NT.8) the transform of $F_n$ is evaluated at $-5/2+i\xi$ and has the factor $(i\xi)^n$, with the cancellation in NT4. In the denominator it is evaluated at $-1/2+i\xi$ and has the factor $(2+i\xi)^n$. The denominator angular factor again has fixed strictly positive norm. Its multiplier $1/\cos(\pi z/2)$ has size comparable to $e^{-\pi|\xi|/2}$ on that line. By (NT.6), (NT.9) and $|\xi|\le|2+i\xi|$, the contribution to the numerator from $|\xi|\ge1$ is bounded by the denominator density integrated with the extra factor $C/(1+|\xi|)^2$. The normalized denominator density escapes every bounded frequency interval, by the same argument as in NT4 now using $(4+\xi^2)^n$. The contribution to the numerator from $|\xi|\le1$ is bounded independently of $n$ and the denominator tends to infinity. This proves that (NT.8) can tend to zero.

These examples may even use trigonometric polynomials in the angle. For the coupled examples project the smooth profiles to a sufficiently long symmetric finite Fourier interval separately for each $n$. This preserves the radial support and every radial moment at each angle. Convergence in all fixed smooth norms gives convergence of the quantities in (NT.8), by the formulas on their respective lines and the uniform compact radial support. The same argument applies to the sharpness example of NT4. Choose an accuracy sufficient for each positive ratio. Thus the examples are compatible with angular analyticity of the velocity. The physical assertions follow by the fixed-profile approximation and a diagonal choice as in NS6. In all cases a strictly positive defect survives on every selected finite member despite the absence of a common gain factor across these profiles.
