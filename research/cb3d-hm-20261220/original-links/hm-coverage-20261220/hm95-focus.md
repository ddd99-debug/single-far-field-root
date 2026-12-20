# Focusing seed. Four assigned corner coefficients and simultaneous real control of the two unwanted ones

Native HM author proof. I use the exact parabolic collar and potential of [hm95-radial.md](hm95-radial.md), abbreviated R, and the local angular computation of [hm95-radial-allk.md](hm95-radial-allk.md). This argument concerns an auxiliary **entire three-dimensional incident wave** and the mixed central graph. It makes no assertion that this wave is the actual prescribed plane or that any particular satellite arrangement produces it.

## 1. Statement

Let the disk be the unit disk in $u=(y,z)$, $\rho=|u|$, with a smooth radial graph as in (R1), exactly $x=(\rho^2-1)/2$ on an inner collar of the rim. Use the lower mixed problem of R with zero Dirichlet data on this graph, zero Neumann data on the exterior plane and the even outgoing end for the scattered field. Fix **any** real $k>0$.

Write $\ell=\arg(z+iy)$ for azimuth. In the straight meridian coordinates $(r,\theta)$ of (R3), put $\alpha=3\pi/4$, $\lambda_j=(2j+1)2/3$ and $\phi_j=(2/\alpha)^{1/2}\cos(\lambda_j\theta)$. Work with the field multiplied by $\sqrt\rho$. The four corner coefficients $C_j$ below multiply $r^{\lambda_j}\phi_j$, with a specified convention at the first resonance. The conclusions are as follows.

* For any nonempty open interval $I$ compactly inside $(0,1)$ there is a smooth complex density $a$ compactly supported in $I\cup(-I)$ and even, so that the incident wave
$$
        P_a(X)=\int_{S^2} a(\omega_x)e^{ik\omega\cdot X}\,d\omega
                                                               \tag{J1}
$$
gives the mixed total $U$ with
$$
               C_0=C_2=0,\qquad C_1=1,\qquad C_3=i .             \tag{J2}
$$
In fact all four complex values can be assigned. The density is rotation invariant about the $x$ axis and even in the mirror $x=0$. Its support avoids the two poles and that mirror. It is also invariant under the reflection $y\mapsto-y$.
* For the fixed incidence so chosen, the derivative of $(C_0,C_2)$ in each real azimuthal harmonic is onto $\mathbb C^2$ over the reals. Use real height changes $h(\rho)b_m(\ell)$, where $b_0=1$, or $b_m=\cos(m\ell)$ or $\sin(m\ell)$ for $m>0$. The smooth $h$ may be compactly supported in **any** prescribed nonempty open subinterval of the exact parabolic collar. The outputs are the two coefficients in the same azimuthal projection. This is real rank four per real harmonic, including the $y$-reflection-even cosine choice.
* For radial mixed totals of this type the same shape result holds for any choice $C_0=C_2=0$ and $\Im(\overline{C_1}C_3)\ne0$. Thus one can impose (J2) in the radius convention of [guide-primal](../hm-20261220/guide-primal.md) as well. Its radius is $\sqrt2 r$ and the changes of the two surviving coefficients are just fixed nonzero real factors. To get $1,i$ in that convention choose $C_1=2,\ C_3=i\,2^{7/3}$ here.

The mixed total at (J2) has four continuous derivatives up to the corner, but is not $C^5$ there. This deliberately leaves a nonintegral power at $14/3$. The theorem is about the central seed and individual real ranks. It does not bound a simultaneous right inverse over unbounded $m$.

## 2. The first resonance

In the coordinates of R let $\widehat U=\sqrt{\rho}\,U$ and $t=\log r$. For angular order $m$ the scalar equation is
$$
 (\partial_t^2+\partial_\theta^2+r^2 V_m)\widehat U_m=0,\qquad
 V_m=v_m+r V_{m,1}(\theta)+r^2 V_{m,2}(\theta)+O(r^3),
                                                               \tag{J3}
$$
with the mixed endpoints of (R3). All potential coefficients are real and analytic near the corner. Here $v_m=2(k^2+1/4-m^2)$ and $V_{m,1}=2\sqrt2(k^2-1/4+m^2)\cos\theta$. The exact meridian transformation accounts for the original three-dimensional radial weight.

For this section fix $m=0$ and suppress its subscript. The two resonant exponents needed are $p=\lambda_0$ and $p=-\lambda_3$. Let $\phi_l$ be their respective angular factors, indices $l=0,3$, and $\phi_{l'}$ the angular factor for $p+4$, indices $l'=3,0$. Set
$$
 \begin{split}
     A(p)&=-v/[4(p+1)],\\
     (\partial_\theta^2+(p+3)^2)B_p&=-V_1\phi_l,\\
     M&=\int_0^\alpha V_2(\theta)\phi_0(\theta)\phi_3(\theta)\,d\theta,\qquad
     c_p=-M/[2(p+4)],\\
     (\partial_\theta^2+(p+4)^2)D_p
          &=-(V_2+vA(p))\phi_l-2(p+4)c_p\phi_{l'},\qquad
                   \int_0^\alpha D_p\phi_{l'}\,d\theta=0 .
 \end{split}                                                       \tag{J4}
$$
Use Neumann at zero and Dirichlet at $\alpha$ in both equations. The first angular equation is invertible since $|p+3|$ is $11/3$ or $5/3$. In the second, orthogonality of the distinct angular modes makes the right side orthogonal to its one-dimensional kernel. These choices give real smooth angular solutions. Define
$$
      S_p=r^p\phi_l(1+A(p)r^2)+r^{p+3}B_p+
                 r^{p+4}(D_p+c_p t\phi_{l'}).                   \tag{J5}
$$
Substitution gives strip residual $O(r^{p+5}(1+|t|))$, with the same bound after fixed strip derivatives. Indeed the new resonant term contributes $2(p+4)c_p r^{p+4}\phi_{l'}$, exactly the component unavailable to the angular equation alone. In fact for this exact paraboloid the resonant projection is **zero**. In the variables $P,Q,S,T$ of R §2,
$$
      P^2+Q^2=2+2\sqrt2 S+S^2+T^2,\qquad
      P^{-2}+Q^{-2}=2-2\sqrt2 S+3(S^2+T^2)+O(r^3).
$$
Thus $V_{m,2}=k^2+3(1/4-m^2)$ is independent of the angular variable. In particular $M=0$ and both $c_p$ vanish in (J4). The displayed logarithmic terms track the resonant projection before using its vanishing. No absence of logarithms at arbitrary higher orders is assumed.

Every radial mixed energy solution in a corner neighborhood has the expansion
$$
 \widehat U=C_0 S_{\lambda_0}
                +C_1 r^{\lambda_1}\phi_1(1+A(\lambda_1)r^2)
                +C_2 r^{\lambda_2}\phi_2
                +C_3 r^{\lambda_3}\phi_3+E_{29/6}.                \tag{J6}
$$
Here $E_b$ denotes the cutoff remainder $e^{bt}H^2(dt\,d\theta)$ of R §3. The convention for $C_3$ is the orthogonal normalization in (J4). In particular when $C_0=0$, $C_3$ is the free coefficient at $\lambda_3$ without a resonant term.

For proof use (R5), then replace its first term by $C_0 S_{\lambda_0}$ and add the degree-two correction of the $\lambda_1$ term. These additions have exponents strictly above $7/2$. For the new $E_{7/2}$ remainder, the flat strip load belongs to $e^{(29/6)t}L^2$. Indeed the potential acting on it gains two powers, the residual of $S_{\lambda_0}$ begins at $\lambda_0+5$, that of the corrected $\lambda_1$ term begins at $5$, and that of the free $\lambda_2$ term at $16/3$. The strip inverse and mode comparison of R §3 from $7/2$ to $29/6$ add just the $\lambda_3=14/3$ mode. This gives (J6) and bounded coefficient maps on homogeneous solutions with a fixed local energy norm.

At (J2), the first surviving terms $r^2\phi_1$ and $r^4\phi_1$ are polynomials in the straight coordinates. For the remainder in (J6), the pointwise estimate through each fixed order of strip derivatives is $O(r^{29/6})$. Indeed on each translated unit strip use a slightly larger strip with uniform interior and flat single-face estimates for the Laplacian, applied to $E_{29/6}$ with the smooth explicit residuals and the bounded smooth potential. To spell out the iteration, one can take tangential $t$ differences preserving the two angular conditions, use cutoff energy estimates, then recover $\partial_\theta^2$ by the equation. Induction and Sobolev embedding bound each derivative by a constant times the local $L^2$ norm on an enlarged strip and finitely many norms of the explicit loads. All such terms are $O(r^{29/6})$ there since the remaining residuals start at exponents strictly greater than $29/6$. Cartesian derivatives of order $j$ cost $O(r^{-j})$ times strip derivatives of order at most $j$. Hence the remainder and the $14/3$ term have continuous derivatives through order four with zero jets of those orders at the vertex. The nonzero $14/3$ term along $\theta=0$ precludes a fifth-order Taylor expansion. The coordinate change and factor $\sqrt\rho$ are analytic and nonsingular, so this also tests the physical meridian regularity.

## 3. A triangular family of outgoing dual tests

For $j=0,1,2$ take the radial outgoing singular tests $Z_{j,0}$ of (R7). For $j=3$ use the cutoff field $\rho^{-1/2}S_{-\lambda_3}$ and solve for its finite-energy correction as in R §4. In fact by (J5) the three-dimensional residual off the edge is $O(r^{-5/3}(1+|t|))$. Multiplication by $r$ makes it square integrable in the physical measure comparable to $r\,dr\,d\theta\,d\ell$. By angular Poincaré the unmultiplied residual defines a bounded functional on mixed graph-zero energy tests. The outgoing mixed inverse exists by [oblique-edge.md](oblique-edge.md) §1. Its solution with the negative residual as load gives the required energy correction. Thus $Z_{3,0}$ satisfies the actual mixed equation away from the edge, and its correction belongs to $E_0$ in conjugated strip coordinates, since the strip load of the cutoff profile has positive exponent $1/3$ up to a logarithm. No distributional value through a divergent singularity is required.

Denote by $F_j$ the FF4 far field of the even free end of $Z_{j,0}$. These far fields are linearly independent over $\mathbb C$ on any open pair of latitude bands in (J1). Indeed every $F_j$ is rotation invariant and mirror even by the radial construction and the end reflection. It is real analytic on the sphere by taking a radial cutoff of the free even end and the Fourier transform of its compact Helmholtz residual. Vanishing of a combination on an open band gives vanishing on the sphere, hence vanishing of the field in the connected lower fluid by exterior uniqueness and continuation. This contradicts the most negative nonzero coefficient of the combination. The possible lower-order resonance of the most singular test cannot cancel its own leading power.

Use the unconjugated Green identity for
$U\partial_\nu Z_{j,0}- Z_{j,0}\partial_\nu U$
on the fluid with a small tube removed. The hemisphere term is
$-\tfrac12\int_{S^2}a(\omega_x)F_j(-\omega)\,d\omega$
by the outgoing pairing and evenness, exactly as in (E6) after superposition. On both graph and plane the boundary terms are zero. The inner tube gives
$$
   2\pi\int_0^\alpha
       \big(\widehat Z_{j,0}\partial_t\widehat U
                    -\widehat U\partial_t\widehat Z_{j,0}\big)d\theta ,
$$
since the radial normal points into the removed tube and the meridian scale and factors of $\sqrt\rho$ cancel as in (R9). For $j=0,1,2$ this equals $2\pi(2\lambda_j C_j)$ by the same coefficient extraction.

For $j=3$, multiply (J6) and the expansion for the new test in this pairing. Average over $T<t<T+1$ as $T\to-\infty$ to discard all remainders. The energy correction meets only positive powers and the remainder weight $29/6$ exceeds the worst singular magnitude $14/3$. The pairing is constant in the tube radius since the two fields satisfy the same homogeneous meridian equation there. Therefore any strictly negative powers in the finite expansion must cancel. Equivalently their unit-interval averages are polynomials in $T$ times distinct real exponentials, which cannot be bounded at $-\infty$ unless the growing coefficients vanish. The zero-exponent pairings are the opposite principal $14/3$ powers, and the two resonant interactions between $S_{-\lambda_3}$ and $C_0 S_{\lambda_0}$. The product of the two degree-two corrections has orthogonal angular factors, and the $D_p$ terms give zero by (J4). The coefficient from the logarithmic corrections is
$$
       C_0\left((2\lambda_3c_{\lambda_0}
                       +2\lambda_0 c_{-\lambda_3})t
                         +c_{\lambda_0}-c_{-\lambda_3}\right).
$$
The coefficient of $t$ vanishes by (J4). Thus
$$
  \int_{S^2} a(\omega_x)F_j(-\omega)\,d\omega
       =4\pi\left(2\lambda_j C_j+
           \mathbf1_{\{j=3\}}(c_{\lambda_0}-c_{-\lambda_3})C_0\right).
                                                               \tag{J7}
$$
This triangular matrix is invertible, and is diagonal by the explicit quadratic potential calculation above. The four functionals on the left are complex linearly independent on even smooth densities supported in the prescribed bands. Indeed any combination vanishing against them gives zero on the bands by rotation invariance, reflection and arbitrary testing in $I$. Hence the map is onto $\mathbb C^4$ by finite-dimensional linear algebra.

For an explicit choice write $f_j(\omega)=F_j(-\omega)$ and choose a smooth nonnegative even weight $\chi(\omega_x)$ supported inside the bands, positive on a smaller open band pair. The matrix $\int\chi f_j\overline{f_l}\,d\omega$ is positive definite by the same independence. Solve its four-by-four system with the right side of (J7), and use $a=\chi\sum_l d_l\overline{f_l}$ for the resulting coefficients $d_l$. This realizes **exactly** the desired values with a smooth axisymmetric mirror-even density.

## 4. Four real shape rows in every azimuth

Fix the resulting incidence. For each $m$ use the tests $Z_{0,m},Z_{2,m}$. The construction of (R7) at $j=2$ works for every fixed $m$, since the exponents, angular endpoints and energy test for the residual are unchanged. The only modifications are $v_m,V_{m,1}$ from (J3). Use the real angular harmonic $b_m$ throughout. The Eulerian derivative at a real height perturbation $h(\rho)b_m(\ell)$ supported away from the rim is outgoing, with graph value $-h b_m U_x|_f$ and zero Neumann plane data. The incident wave is held fixed during differentiation. The real analyticity on a fixed finite family of such shapes, and the formula (R9) for each of $j=0,2$, follow by the same pullback and tube comparison. The only properties of the incident wave needed for this derivative are that it is fixed and that the total is radial. No independence of $x$ is used here.

If the real rank were below four, there would be complex numbers $\beta_0,\beta_2$, not both zero, with
$$
          \Im(U_x|_f\,Q_x|_f)=0,\qquad
                    Q=\beta_0 Z_{0,m}+\beta_2 Z_{2,m} .          \tag{J8}
$$
Here the test denotes the meridian factor after angular integration. The nonzero real constants in (R9) have been absorbed into the $\beta_j$. The equality holds throughout the parabolic collar by testing arbitrary real $h$, even when using only an open subinterval, by the local real analyticity along the open wall proved in R §6. By (R4) the same equality holds for the product of the two flat graph derivatives.

After inverse phase rotations of the two factors, take $C_1$ real and nonzero. Now $\Re U$ starts at $\lambda_1=2$ and $\Im U$ at $\lambda_3=14/3$, with gap $\delta=8/3$. These facts follow from (J6) because $C_0=C_2=0$ and $A(\lambda_1)$ is real. In (J8) let $j$ be the largest index with nonzero coefficient, so $j=0$ or $2$. The most singular coefficient of $Q$ must be real by the leading term of (J8). Its imaginary part cannot vanish identically in the corner neighborhood. Otherwise the real harmonic times $Q$ would be a real outgoing solution by interior continuation and hence zero off the edge, contradicting its leading singular power. The most negative orders of the real and imaginary parts, or the first positive exponent of the latter, are given by (R7), reality of its singular cutoff, and (R6) for all the homogeneous energy parts. Thus $\Re Q$ starts at $q=-\lambda_j$ and (J8) forces $\Im Q$ to start at $q+\delta$. If it did not, the two products in the imaginary part would have different leading orders and could not cancel.

For completeness the four possible leading exponents in this argument are drawn from
$$
             2,\quad 14/3,\quad -2/3,\quad -10/3.
$$
Indeed $q+\delta$ equals $2$ or $-2/3$. To compare (J8) through relative power three we need the following expansion for the flat derivative of each of the four real fields, with its own leading coefficient $a\ne0$, exponent $p$ and azimuthal order $m'$:
$$
 \begin{split}
  r^{-1}\partial_\theta\widehat Y(r,\alpha)
    &=a r^{p-1}\Big(1+B r^{4/3}+A_{m'}(p)r^2+
                      D r^{8/3}+B_{m'}(p) r^3+r^{3+\gamma}L(t)\Big),\\
  A_{m'}(p)&=-\frac{k^2+1/4-(m')^2}{2(p+1)},\qquad
  B_{m'}(p)= \frac{k^2-1/4+(m')^2}{2(p+1)} ,
 \end{split}                                                       \tag{J9}
$$
where $L$ belongs to $L^2(dt)$ on the left and $0<\gamma<1/6$ may be decreased. The free coefficients written $B,D$ need not be specified.

Here are details covering in particular the extra negative order in this application. The relative quadratic term is (R8). For the cubic term the solution of the angular equation forced by $-V_{m',1}\phi_l$, with $|p|=\lambda_l$, is
$$
  \sqrt{2/\alpha}\,2\sqrt2(k^2-1/4+(m')^2)
  \left(-\frac{\cos((p+1)\theta)}{8(p+2)}
        -\frac{\cos((p-1)\theta)}{16(p+1)}
        +\frac{p\cos((p+3)\theta)}{16(p+1)(p+2)}\right).
$$
Every displayed denominator is nonzero for the listed exponents. The angular operator is $\partial_\theta^2+(p+3)^2$. The cosine product formula verifies the equation, and the data follow from $\cos(p\alpha)=0$ and $\sin(3\alpha)=\sin\alpha$. The derivative at $\alpha$ divided by $\phi_l'(\alpha)$ is $B_{m'}(p)$ since $\cos(3\alpha)=-\cos\alpha=1/\sqrt2$.

For a positive leading exponent, reinsert (R6) in the strip equation, subtract the cubic correction, and shift the remaining weight to $p+3+\gamma$. The next free power to be included is $p+8/3$, while the potential applied to the $p+4/3$ power starts at $p+10/3>p+3+\gamma$. For $p=-2/3$ use (R7) and shift the energy correction to $5/2$ after extracting its $2/3$ term. Its extra strip load is $O(r^{10/3})$ and the potential on its leading energy power gives $O(r^{8/3})$. This retains the power $2$ and works also after adding a homogeneous energy solution. For $p=-10/3$ use (R7) directly. Its energy remainder $E_0$ is already smaller than the required order. The other possible singular cutoff, at $-2/3$, enters with relative power $8/3$ and its own corrections are higher than the required order. The trace estimate of R §3 gives exactly (J9).

In $\Im(U_x Q_x)$ the two products of real and imaginary parts must have opposite nonzero principal coefficients. After canceling these, compare the successive orders using (J9) on unit intervals of $t$ tending to $-\infty$, as in (R11). No pair of lower nonconstant powers sums to two or three. Thus separately for $E=A,B$ the comparison forces
$$
    E_0(2+\delta)-E_0(2)
             =E_m(q+\delta)-E_m(q) .                             \tag{J10}
$$
Here $E$ denotes the scalar coefficient functions of (J9), unrelated to strip remainders. Put
$$
           D_U=3(3+\delta)=17,\qquad
           D_Q=(1+q)(1+q+\delta)
                       =\begin{cases}1&j=0,\\ -7/9&j=2.\end{cases}
$$
By (J9)–(J10),
$$
  \frac{k^2+1/4}{D_U}=\frac{k^2+1/4-m^2}{D_Q},\qquad
  \frac{k^2-1/4}{D_U}=\frac{k^2-1/4+m^2}{D_Q}.
$$
Addition gives $D_U=D_Q$ since $k>0$, impossible. This excludes the real annihilator and proves all four rows for every azimuth. For example the four real row functions in (R9), after separating real and imaginary parts, give real vectors of values spanning $\mathbb R^4$ on any chosen open subinterval. Select four points giving independent columns and approximate their point masses by real smooth radial bumps supported there. The column determinant stays nonzero at sufficiently small bump widths. Sine and cosine decouple by orthogonality. No finite truncation of the outgoing field or choice of phase of an unknown incoming atom is used.

The incident wave (J1) generally depends on $x$. In particular its vertical derivative cannot be dropped to infer an outgoing homogeneous pole on the isolated graph. The vanishing conditions here concern the true mixed total for the stated auxiliary incidence only. Its use as a local target under a single externally incident plane requires the separate radiation and geometry arguments of the focusing construction.
