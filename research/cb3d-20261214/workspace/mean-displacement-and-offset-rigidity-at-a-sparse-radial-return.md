# Mean displacement and offset rigidity at a sparse radial return

## Statement

In three dimensions take \(k>0\), a unit \(d\), and exactly \(p(X)=e^{ikd\cdot X}\). An original sound-soft obstacle is bounded, nonempty, open and connected, with connected compact smooth embedded one-sided entire boundary and connected own exterior. No restriction on genus is made. Its Helmholtz total \(U=p+s_{\rm out}\) vanishes on the wall, with outgoing correction and far term \(e^{ikr}F(\theta)/(4\pi r)\). Continue \(U_+=U\) and \(U_-=\bar U\) from real points and put
\[
                A_\epsilon=e^{\epsilon ikd\cdot X}-U_\epsilon
                        \qquad(\epsilon=\pm1).
\]
The powers and dot products in the following coordinates are complex bilinear.

Use a fixed center \(Y\), a real orthonormal frame \(n,v,e\), and
\[
 B=(n-iv)/2,\quad w(u)=n+iv+u e-u^2 B/2,\quad
 X=Y+s w(u)+a B,\quad\alpha=d\cdot w(u).
\]
Work over a connected open polydisk of \(q=(a,u)\) with \(\alpha\ne0\), for a sequence \(R\to\infty\). Use
\[
                       z=\alpha s/R^2
\]
on a disk about a fixed \(\sigma\in\{1,-1\}\) missing zero. The functions of \(z,q\) obtained from the corrections are denoted by \(A_{\epsilon,R}\). Suppose these are holomorphic on this product, on the chosen determinations, with
\[
          \log|A_{\epsilon,R}|\le C R
                                                        \tag{1}
\]
on each compact subset, constants allowed to depend on the subset. It is enough to have these conditions for all sufficiently large indices. The only equations used for the corrections are the two scalar Helmholtz equations. In particular this applies on the usual clear charts where the real line
\[
                         w(u)\cdot(y-Y)=a
\]
avoids the complete wall, with a continuous leading square root over the wall. It also applies to continued branches retaining (1).

For each \(R\) suppose there is a nonempty finite family, proper over the base, of simultaneous zeros of the two totals in this chart, collapsing to \(z=\sigma\). Precisely, use all roots of a monic polynomial in \(z\) with holomorphic coefficients on the base, each giving a simultaneous zero, and assume
\[
                 \sup |z_j(q)-\sigma|=o(1)                         \tag{2}
\]
locally uniformly over all roots. Allow collisions, arbitrary multiplicities and degrees \(N_R\) with **no uniform bound**. No rate in (2) is required. The common surfaces in the nonempty sparse bands of [R2398](sparse-radial-bands-for-common-surfaces-over-every-cleared-nonaxial-line.md) give families of this kind upon centering and rescaling. The theorem below needs only (1)–(2) and the stated equations and zeros, independently of that application.

The holomorphic mean displacement and its real part will be written
\[
       D_R=\frac{ikR}{N_R}\sum_j (z_j-\sigma),\qquad L_R=\Re D_R.
\]
The \(L_R\) are locally bounded. Pass to any subsequence on which \(L_R\to L\) locally uniformly. Such subsequences always exist, and \(L\) is pluriharmonic. Define the upper growth functions **on that sequence**, using one and the same sequence for both signs,
\[
 h_\epsilon(q)=
 \limsup_{\substack{R\to\infty\\ (z,q')\to(\sigma,q)}}
                    R^{-1}\log|A_{\epsilon,R}(z,q')|.                \tag{3}
\]
These are finite plurisubharmonic functions. The following conclusions hold even for a single sparse family at these prescribed radial heights.

1. \(h_\epsilon\ge\epsilon L\). On each disk of offsets \(a\) at fixed \(u\), \(h_\epsilon\) is locally Lipschitz. On the open set of that disk where
   \[
                         h_\epsilon>\epsilon L
   \]
   it is locally **constant in the offset**. At every smooth upper contact of its restriction to the disk, the real differential in \(a\) is either zero or \(\epsilon\,d_a L\), with the latter alternative required at points of equality. More precisely at any point with \(d_a L\ne0\) there is a neighborhood in that disk where \(h_\epsilon=\max(\epsilon L,c)\) for some constant \(c\).
2. If either growth function varies in the offset on even one such disk, the limiting \(L\) is forced by that growth function alone among **all** the proper families on this sequence. Consequently the holomorphic displacements after subtraction of their imaginary constants at a fixed base point have identical limits for all families whose means converge in real part on this sequence. This assertion compares families on one connected base, including different portions of a common divisor. The growth function in the assertion is the upper limit (3) on the full chosen sequence.
3. On any open set where neither \(h_+\) nor \(h_-\) is constant in the offset on any open subdisk at fixed \(u\), one has \(h_+=L,\ h_-=-L\). There the following strengthening holds locally uniformly over **every** simultaneous zero with \(z\to\sigma\), including those outside the selected family:
   \[
                     -kR\Im z=L(q)+o(1).                            \tag{4}
   \]
   For a holomorphic selection on a fixed polydisk in this region this determines the scaled displacement itself up to an imaginary constant in \(ikR(z-\sigma)\), with convergence of every derivative of positive order.

The transverse restriction to \(z=\sigma\) in (3) need not be a generic slice for any ambient weak limit. The conclusions do not exclude offset plateaus. They also do not show that two distinct physical walls force radial escape in this chart. The general one-plane problem is open.

## Proof

### The growth bound and displaced fibers

For the physical clear charts the correction is the conormal single layer with signed kernel \(e^{\epsilon ik r_y}/(4\pi r_y)\) and \(r_y^2=(X-y)^2\), obtained by Green representation of the zero-extended total and conjugation. Here
\[
        r_y^2=2s(a-w\cdot(y-Y))+(Y+aB-y)^2 .
\]
Uniform separation of the first factor after division by \(s\), and a leading root on the compact wall, give the holomorphic choices on a small product by the convergent square root near one. Both signs obey (1). For the application of (2), in the notation of R2398 take a nonempty proper band between consecutive cuts of real parts of \(t=\sqrt{\sigma\alpha s}\) of heights \(R,R+o(R)\). There \(|\Im t|\) is bounded and \(z=\sigma(t/R)^2\). The polynomial is obtained by counting the finite proper divisor with its projection multiplicities. On a local product of small disks about a fiber use the argument principle and symmetric polynomials, which agree on overlaps. One uses a single choice of the marking carrying the family. No existence of such a band follows just from an arbitrary real second wall.

At every simultaneous zero in a smaller product,
\[
          R^{-1}\log|A_{\epsilon,R}|=-\epsilon kR\Im z+O(R^{-1}).
                                                                    \tag{5}
\]
This uses the incident term with \(d\cdot X=R^2z+d\cdot(Y+aB)\). Both signs and (1) give \(|R\Im z|\le C\). Thus the mean has bounded real part locally. The usual interior harmonic estimates or the disk real-part estimate in each complex variable give compactness after subtracting the imaginary constant at a fixed point. This also gives pluriharmonicity of \(L\). Formula (5) on the whole family gives \(h_\epsilon\ge\epsilon L\). For plurisubharmonicity use the upper limit also at points off the slice. It is upper semicontinuous by definition, and satisfies disk submeans by translating disks to realizing sequences of centers and using reverse Fatou with (1). Its restriction to the slice is finite by the lower bound just proved.

The following observation permits disks which cut the family obliquely. On an interior compact base polydisk replace the fibers by
\[
                        a=A+b(z-\sigma),\qquad u=U_0,                \tag{6}
\]
where \(b\) stays in any fixed bounded disk. Use a small fixed circle about \(\sigma\) so all arguments on and inside it stay in a larger compact base polydisk, including for slightly enlarged parameter disks. There are exactly \(N_R\) roots inside this circle, with multiplicities, of the polynomial after substitution. Indeed (2) prevents any root on the contour throughout the homotopy from \(b=0\), and forces all the new roots to satisfy (2) too. Their first and second moments
\[
           M_j(A,U_0,b)=\frac R{N_R}\sum (z-\sigma)^j,\qquad j=1,2
\]
are holomorphic by the argument principle and satisfy
\[
                        \partial_b M_1=\tfrac12\partial_A M_2.
                                                                    \tag{7}
\]
To see this, let \(P\) be the substituted polynomial expression, a holomorphic function on the disk. In the differentiated contour formula for \(M_j\), integrate by parts in \(z\) to replace \((z-\sigma)^j\partial_z(\partial P/P)\) by \(-j(z-\sigma)^{j-1}\partial P/P\). Now \(P_b=(z-\sigma)P_A\). This includes identically repeated factors. By (2), (5), \(\Im M_2=o(1)\) uniformly. Interior disk estimates bound \(\partial_A M_2=o(1)\). Integrating (7) proves
\[
             \Re(ikM_1(A,U_0,b))=L(A,U_0)+o(1)                       \tag{8}
\]
uniformly on the original smaller compact sets. An estimate on the locations of individual labeled branches under the tilt has not been used.

### Disks through a maximum, with different normal and tangential scales

Fix a sign and write
\[
      G=\sqrt{s}\, A_{\epsilon,R},\qquad c(u)=k^2/\alpha(u),\qquad
      D=\partial_u+\frac{\alpha'}{\alpha}z\partial_z.
\]
This changes (3) and (5) by at most \(O(\log R/R)\) on compact sets. The metric in \(s,a,u\) is \(2\,ds\,da+s^2du^2\). Indeed \(w^2=B^2=w\cdot w'=B\cdot w'=0,\ w\cdot B=(w')^2=1\). The equation before conjugation has Laplacian
\(2\partial_s\partial_a+s^{-1}\partial_a+s^{-2}\partial_u^2\).
The square-root factor removes the first-order offset term and is constant under differentiation at fixed \(s\). Changing to \(z\) gives
\[
                \big(2\partial_z\partial_a+R^2 c(u)
                     +R^{-2}\alpha z^{-2}D^2\big)G=0.               \tag{9}
\]

Here is the disk estimate we need. All centers \(P=(z_0,a_0,u_0)\) stay on an interior compact set. Let \(m\ge1\) be real. At \(P\) suppose that \(G(P)\ne0\) and for small \(X=(Z,A,U_1)\)
\[
 g(X)=\frac{G(P+X)}{G(P)}e^{-R p\cdot X},\qquad
          |g(X)|\le \exp(CR(m|Z|^2+|A|^2+|U_1|^2)).                \tag{10}
\]
Use the convention that a real differential is \(\Re(p\cdot dX)\). The neighborhood and \(C\) in (10) are fixed. Assume \(p_a,p_u\) are uniformly bounded, \(|p_a|\ge c_*>0\). Initially allow \(|p_z|\le C_m\), depending on \(m\). For all sufficiently large \(R\) at each fixed \(m\), put
\[
              V=(p_a,p_z,0),\qquad
              b_0=\tfrac R2(2p_zp_a+c(u_0)).
\]
Then \(|p_z|\le C_0,\ |b_0|\le C_0\sqrt m\), with \(C_0\) independent of \(m\), and for some \(c_1>0\) independent of \(m\)
\[
                   |e^{b_0 t}g(tV)-1|\le\tfrac12
                        \qquad (|t|\le c_1/\sqrt m).                \tag{11}
\]
The lower threshold on \(R\) may depend on \(m,C_m\).

To prove the estimate, \(g(0)=1\) and \(g'(0)=0\) by (10). Cauchy bounds with radii proportional to \(1/\sqrt{Rm},1/\sqrt R,1/\sqrt R\) give \(|g_{za}(0)|\le C'R\sqrt m\), and all twice differentiated terms in \(D^2g\) at zero are \(O(Rm)\). After conjugation and division of (9) by \(2R\) we have
\[
   (\partial_V+b_0)g=\mathcal L(X,\partial)g,\qquad
   \mathcal L=-R^{-1}\partial_Z\partial_A
       -\tfrac R2(c(u_0+U_1)-c(u_0))
       -\tfrac1{2R^3}(\alpha z^{-2}D^2)_{P+X,\,\partial+Rp}.          \tag{12}
\]
The last notation means to expand in derivatives and replace them by the indicated shifted derivatives. At zero the last term is \(o(1)\) for fixed \(m,C_m\). This proves the bound on \(b_0\) and then that on \(p_z\) by the lower bound for \(|p_a|\).

Set \(H(t,X)=e^{b_0t}g(X+tV)=\sum_{\ell\ge0} H_\ell(X)t^\ell\). The equation in \(t\) is
\[
           H_t=\mathcal L(X+tV,\partial_X)H .
\]
The coefficients of the translated operator are holomorphic on a fixed small disk in \(t\) and polydisk in \(X\), with the shift by \(Rp\) as in (12). Write the operator coefficients in powers of \(t\) as \(\mathcal L_r\). The multiplication term involving \(c\) is independent of \(t\), since \(V_u=0\).

We give a uniform coefficient estimate to avoid a loss of a factor \(\sqrt m\) in the disk radius. For each target integer \(1\le j\le c_2 R\), with a fixed small \(c_2>0\), use radii, up to a fixed common small constant,
\[
           \sqrt{j/(Rm)},\qquad \sqrt{j/R},\qquad j/R.
\]
Take \(j+1\) nested polydisks with these radii decreasing linearly to half of their initial values. Write \(\|\cdot\|_\ell\) for the sup norm on disk \(\ell\) starting at zero. By (10), \(\|H_0\|_0\le e^{C'j}\). From disk \(\ell\) to \(\ell+1\), Cauchy and holomorphic coefficient estimates give
\[
             \|\mathcal L_r f\|_{\ell+1}
                      \le C_3^{r+1}j\sqrt m\,\|f\|_\ell .           \tag{13}
\]
Indeed the first term of (12) costs \(O(j\sqrt m)\). The second costs \(O(j)\) by the third radius. Derivatives in \(Z,A,U_1\) cost at most constants times \(\sqrt{jRm},\sqrt{jR},R\), respectively, with the analogous product bounds to second order. The last term of (12) thus costs at most \(C( R^2+jRm)/R^3\) before the geometric coefficient factor, which suffices for \(R\ge m\). The analytic coefficient bounds in \(t\) are uniform by the bounds on \(p,V\). The shorter third radius is useful for the varying zeroth-order term.

Use
\[
          (\ell+1)H_{\ell+1}=\sum_{r=0}^{\ell}\mathcal L_r H_{\ell-r}.
\]
Inductively \(\|H_\ell\|_\ell\le e^{C'j}(C_4 j\sqrt m)^\ell/\ell!\) for \(\ell\le j\). In the induction step after division by the proposed bound, the sum is at most
\((C_3/C_4)\sum_{r\ge0}(C_3/C_4)^r\) by (13) and \(\ell\le j\). Choose \(C_4\) large enough. This gives \(|H_j(0)|\le(C_5\sqrt m)^j\). For \(j>c_2R\) use the circle \(|t|=c_3/\sqrt m\) with \(c_3\) fixed small. By (10) and the bounds for \(b_0,V\), the supremum is at most \(e^{C_6R}\), hence the same geometric coefficient estimate with an enlarged constant. Summing on a smaller disk proves (11). In particular on this disk
\[
 \left|R^{-1}\log |G(P+tV)|-R^{-1}\log |G(P)|
                                  -\Re(t\,p\cdot V)\right|\le C_7/R .
                                                                    \tag{14}
\]

### The prescribed radial slice

Write \(h=h_\epsilon\). We first prove that if a smooth upper test \(T(a,u)\) touches \(h\) at \(q_*\) and has nonzero offset differential, then
\[
                            h(q_*)=\epsilon L(q_*).                 \tag{15}
\]
Add a centered positive quadratic for strict contact without changing that differential. On a small fixed closed product about \((\sigma,q_*)\), maximize
\[
       R^{-1}\log|G(z,q)|-T(q)-m|z-\sigma|^2 .                      \tag{16}
\]
For each fixed \(m\) take a sequence of indices realizing the defining upper limit at \((\sigma,q_*)\), including the nearby evaluation points, and use maxima at those indices. Their values have lower limit at least zero. All maxima approach \((\sigma,q_*)\) in the successive limit, first \(R\to\infty\) along those indices and then \(m\to\infty\). Indeed (1) forces \(|z-\sigma|=O(m^{-1/2})\) and every diagonal limit as \(m\to\infty\) with the lower bound up to \(o(1)\) must have \(h(q)\ge T(q)\). Strict contact gives the assertion.

For all large \(m\) and then sufficiently large \(R\) along the realizing sequence, the maxima \(P\) are interior with fixed margin. Taylor's formula gives (10) at any such maximum with the differential of \(T+m|z-\sigma|^2\). The offset differential is bounded away from zero. We have the preliminary bound on \(p_z\) for fixed \(m\), and (11) gives the improved bound
\[
                         |z_0-\sigma|\le C_0/(2m)                  \tag{17}
\]
since \(p_z=2m\overline{z_0-\sigma}\).

The line in (14) is exactly (6) with \(U_0=u_0,\ b=p_z/p_a\) and \(A=a_0+b(\sigma-z_0)\). These slopes are uniformly bounded. At fixed large \(m\) **all** \(N_R\) intersections obtained in (6) lie on the disk (11) for sufficiently large \(R\). In fact the parameters \(t=(z_j-z_0)/p_a\) there have modulus at most \(C_8/m+o_R(1)\) by (2), (17), smaller than \(c_1/\sqrt m\). This is where the radius in (11) matters. Evaluate (14) at these intersections, use (5) with the harmless square-root factor, and average. By (8),
\[
             \big|R^{-1}\log|G(P)|-\epsilon L(A,u_0)\big|
                          \le C_9/m+o_R(1).
\]
The liminf bound on the maxima in (16), followed by \(m\to\infty\), gives \(h(q_*)\le\epsilon L(q_*)\). This proves (15). In particular no differential relation for the growth function on an almost-everywhere set of other radial slices would be needed.

For an upper test on just one offset disk at \(u=u_*\), make the contact strict in \(a\). Maximize \(h-T(a)-M|u-u_*|^2\) in a small closed product. As \(M\to\infty\) every maximizing point tends to the contact point and its \(h\) value tends to the contact value, by upper semicontinuity and the competitor at the contact. If \(d_a T\ne0\), apply (15) at these maxima with the adjusted full tests. Passing to the limit proves (15) for the offset tests. At equality \(T\ge h\ge\epsilon L\) forces \(d_a T=\epsilon d_a L\).

### Consequences and uniqueness of the mean

Here are elementary details of the local Lipschitz assertion. With \(u\) fixed take an inner closed disk with a slightly larger compact disk still in the domain. On the latter let \(K\) bound \(|d_a L|\). For any center \(a_0\) in the inner disk take the same small radius \(r\) fitting inside the larger disk. For \(K'>K,\ \delta>0\), compare \(h\) on \(|a-a_0|<r\) with
\[
     h(a_0)+K'|a-a_0|+\delta\big((r-|a-a_0|)^{-1}-r^{-1}\big).
\]
A positive maximum of the difference would lie off \(a_0\) in the interior, giving a smooth upper test of slope greater than \(K\), which is impossible. Letting \(\delta\downarrow0,\ K'\downarrow K\) and interchanging the centers gives the local bound. On the open set of strict inequality the same proof takes \(K=0\). This proves local constancy there.

Where \(d_a L\ne0\) use local real coordinates \((\epsilon L,\Im D)\) on the offset disk with \(D\) holomorphic and \(\Re D=L\). Work in a small open rectangle of these coordinates. A connected component of strict inequality where \(h=c\) is relatively closed as well as open in the part of the rectangle with first coordinate below \(c\), by continuity and local constancy. Thus it fills that part. There cannot be two such components. If none exists take \(c\) below the range. This proves the local maximum formula.

Suppose two limiting means \(L,\widetilde L\) from families on the **same** sequence are being compared. At a given \(u\) where \(h\) varies with \(a\), the two harmonic functions of \(a\) agree. Indeed \(h\) is locally Lipschitz and has nonzero derivative on a positive-area subset of the disk, since otherwise its weak derivative would vanish on the disk and it would be constant. At every such differentiability point both equalities \(h=\epsilon L=\epsilon\widetilde L\) hold by the plateau assertion. Real analytic uniqueness gives coincidence on the disk. Variation on one disk occurs also for a positive-area set of \(u\)'s. To see this choose two fixed offsets witnessing a strict gap at the first \(u\), and an intermediate level. By upper semicontinuity the lower value stays below that level for nearby \(u\). For the higher one the disk submean inequality in \(u\) puts it above the level on a set of positive area there. Real analytic uniqueness in \(u\) at every fixed \(a\) now proves the claim on the connected polydisk. Normalized holomorphic means have unique limits by their real parts and the normalization. Nothing here identifies upper limits formed on different subsequences.

In the two-sided nonconstant regime the plateau assertion forces both equalities everywhere in the indicated open set. Apply (3) and (5) at any sequence of simultaneous zeros there converging to a point of the slice. The two upper bounds give both inequalities in (4), and compactness gives the locally uniform version. The final holomorphic selection assertion follows from the same interior estimates used for \(D_R\). This completes the proof.
