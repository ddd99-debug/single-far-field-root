# Proposition 360. Exponentially small integer samples of a local rotation multiplier

## statement

Suppose \(m\) is a nonzero entire function with
\[
          |m(z)|\le C(1+|z|)^A e^{\gamma|\Im z|},
          \qquad 0\le\gamma<\pi .
\]
For any \(0<a<b\), \(\delta>0\),
\[
  \limsup_{N\to\infty}
   \frac{\#\{j\in[aN,bN]\cap\mathbb Z: |m(j)|<e^{-\delta N}\}}
        {(b-a)N}\ \le\ \frac{\gamma}{\pi}.                            \tag{360.1}
\]
In particular the assertion applies to the spherical multipliers of a nonzero central finite complex rotation measure with rotation angle at most \(\gamma\).

## proof

First
\[
             \int_{\mathbb R}\frac{\log^-|m(x)|}{1+x^2}\,dx<\infty .
\]
Indeed \(m(z)e^{i\gamma z}(z+i)^{-B}\) for an integer \(B>A+1\) is bounded on the upper half-plane. Map the disk conformally there taking zero to a point where this function is nonzero. The submean inequality for its logarithm on concentric circles gives a uniform bound for the means of the negative parts, since the positive parts are bounded. Take radial limits by continuity at all finite boundary points and use Fatou's lemma. The resulting boundary measure has density comparable to \((1+x^2)^{-1}\) by the fractional linear map. Taking \(B\) positive gives the claim. Thus on each fixed positive proportional interval the integral of \(\log^-|m|\) is \(o(N^2)\).

Among the counted integers, those without a zero in the disk of radius \(1/3\) about the integer number only \(o(N)\). Indeed for each such integer the nonnegative harmonic function \(C_1\log(2+N)-\log|m|\) there is at least \(\delta N\) at the center. By the Poisson kernel lower bound on the concentric disk of radius \(1/6\), \(\log^-|m|\) on its real diameter is at least \(c\delta N\) for large \(N\). The diameters are disjoint, so the assertion follows.

For the remaining integers select one zero per disk. They are distinct. Fix \(0<h<a/2\), put \(L=hN\), and integrate the disk formula
\[
 \sum_{|z_\nu-x|<L}\log\frac{L}{|z_\nu-x|}
 =\frac1{2\pi}\int_0^{2\pi}\log|m(x+Le^{it})|\,dt-\log|m(x)|
\]
in real \(x\) from \(aN-L-1\) to \(bN+L+1\), using zeros with multiplicity. The formula follows by removing the zeros in the disk, applying the harmonic mean formula and using the circular mean of the logarithm of each linear factor. Exceptional centers of zero measure do not matter. The right side after integration is at most
\[
      ((b-a)N+2L+2)\big((2\gamma/\pi)L+O(\log(2+N))\big)+o(N^2).
\]
Each selected zero contributes at least
\[
    \int_{-L}^L\log^+\frac{L}{\sqrt{t^2+1/9}}\,dt=(2-o(1))L,
\]
by scaling and integration of \(-\log|t|\) on \((-1,1)\). Divide by \(2L N\), take the upper limit and then let \(h\) decrease to zero. This proves (360.1).

For clarity, averaging rotations at angle \(t\) over uniform axes gives the scalar
\[
       \frac{\sin((j+1/2)t)}{(2j+1)\sin(t/2)}
\]
on degree \(j\), with value one for \(t=0\). The average commutes with rotations and acts by a scalar, since zonal harmonics at a pole span under rotations and the invariant subspace for rotations around the pole within that degree consists only of the zonal line. The scalar is the normalized trace, the sum of weights \(e^{i\ell t}\), \(-j\le\ell\le j\), divided by \(2j+1\). A conjugation-invariant measure may be averaged over conjugations before using its angular pushforward. Integrate the formula against this angular measure, replacing \(j\) by \(z\). The apparent singularity at \(2z+1=0\) is removable, and the bound follows by writing the formula as
\[
       \frac{t}{2\sin(t/2)}\int_0^1\cos((z+1/2)tu)\,du .
\]
Were all integer values zero, subtraction of consecutive unnormalized traces and the degree-zero value would give zero for all cosine moments. Polynomials in \(\cos t\) are dense on the angle interval, so the angular measure would vanish and so would the central measure.

# Proposition 361. Local central rotation averages preserve the exact exterior radius at a single farthest point

## statement

Let \(s\ne0\) be any outgoing Helmholtz germ at the end and \(K\) its smallest compact convex continuation carrier, meaning \(s\) extends as a regular solution on the entire complement of \(K\). Take a center \(c\) at which the maximum \(M=\max_K |y-c|>0\) is attained at only one point. Apply any multiplier \(m(j)\) as in Proposition 360 on spherical degrees \(j\) about \(c\). The resulting outgoing germ has the **same** least exterior radius \(M\) about \(c\). In particular this holds for every nonzero finite central rotation measure supported on angles at most \(\gamma<\pi\), with arbitrary signs and cancellations.

The center condition holds on a dense set of full measure. Thus this applies to the scattered germ of every original obstacle, and to the common germ of any equal pair. The radius is for analytic continuation of the wave, with no identification of \(K\) with a physical solid.

## proof

For the carrier assertion, the exterior of the union of two compact convex sets in three dimensions is connected. From a point outside both choose strict separating linear forms for it against each set. A line through the point perpendicular to the two form vectors misses both sets, giving access to infinity. Thus any two exterior continuations agree throughout the overlap and glue off the intersection. Finite intersections remain carriers, and an empty intersection is impossible by compactness inside one carrier and uniqueness for an entire outgoing solution. The continuations glue off the intersection \(K\) of all carriers. A centered ball is a carrier precisely when it contains \(K\). Almost everywhere the locally Lipschitz convex function \(\max_{y\in K}(|y|^2-2c\cdot y)\) is differentiable, and every maximizing point gives its gradient \(-2y\) there. Equivalently apply existence of the three partial derivatives almost everywhere by one-variable convexity and Fubini, observing that each maximizing affine function must have the corresponding three slopes. The case \(M=0\) excludes at most one center.

Translate \(c\) to zero. Write \(H_j\) for the degree \(j\) angular function of the harmonic end (354.1), so the radial factor is \(r^{-j-1}\). We have
\[
               M=\limsup_{j\to\infty}\|H_j\|_2^{1/j}.
\]
Indeed a cutoff of the scattered germ in any exterior ball with radius larger than \(M\) gives the upper bound by (354.1) and its Newton representation. Conversely the spherical Neumann series in the proof of Proposition 354 converges on every larger exterior than the root limsup and the regular part is entire. This also applies after multiplying by \(m(j)\), which has only polynomial growth on real degrees. In particular the new radius is at most \(M\).

For any \(\epsilon>0\) one can cut \(s\) off to zero near \(K\) with transition in the \(\epsilon\)-neighborhood of \(K\), leaving its end unchanged. The smooth residual source transposed by \(T_0\) is a finite complex measure \(\sigma_\epsilon\) on the segments from the origin to this neighborhood, by the bounded integral kernel on bounded balls. Thus for real orthogonal unit vectors \(a,b\), \(v=a+i b\), the harmonic polynomial \((v\cdot x)^j\) gives
\[
 I_j(v):=\int ((v\cdot x)/M)^j\,d\sigma_\epsilon(x)
        =-(2j+1)M^{-j}\int_{S^2}H_j(\omega)(v\cdot\omega)^j\,d\omega.       \tag{361.1}
\]
This is the Newton expansion of \(-N*\sigma_\epsilon\), in particular independent of the choice of cutoff. The supremum of the absolute angular pairing over \(v\) is equivalent to \(\|H_j\|_2\) up to polynomial factors. In fact average its square over rotations. The resulting form is scalar on that degree by the zonal argument of Proposition 360. Its trace is \(\|(v\cdot\omega)^j\|_2^2\), between a constant times \((1+j)^{-1/2}\) and \(4\pi\) by integrating \((1-t^2)^j\) on \([-1,1]\). Hence
\[
                        \limsup_j\sup_v |I_j(v)|^{1/j}=1.                \tag{361.2}
\]

Suppose the new radius is strictly smaller. For some \(\delta>0\) and all large \(j\),
\[
                \sup_v |m(j) I_j(v)|\le e^{-3\delta j}.
\]
Fix \(0<p<(1-\gamma/\pi)/2\). For each fixed \(0<\eta<1\), put \(L=\lfloor\eta N\rfloor\). By (360.1), for all large \(N\) there are \(q=\lfloor pL\rfloor\) distinct integers \(s_i\) in \([1,L]\) such that
\[
                       \sup_v |I_{N+s_i}(v)|\le e^{-2\delta N}.         \tag{361.3}
\]
Use the Lagrange evaluation coefficients \(b_i\) at zero for these nodes. With nodes ordered, the denominator for \(b_i\) has modulus at least \((i-1)!(q-i)!\). Thus
\[
                         \sum_i|b_i|\le e^{C_p L}
\]
by the numerator bound \(L^{q-1}\) and the factorial estimate.

We show that this forces exponential smallness at \(N\) too. First choose \(\alpha>0\) so small that \(e^{\alpha L}(e L\alpha/q)^q\le e^{-c_p L}\) for some \(c_p>0\) and all sufficiently large \(L\). For \(|\log z|\le\alpha\), interpolation of \(s\mapsto e^{s\log z}\) gives
\[
                      \left|1-\sum_i b_i z^{s_i}\right|\le 2e^{-c_p L}.    \tag{361.4}
\]
Indeed apply the real interpolation remainder separately to the two components, using \(\prod s_i\le L^q\) and derivative bound \(\alpha^q e^{\alpha L}\).

Let \(x_*\) be the unique farthest point. Multiply \(v\) by a unit phase so \(v\cdot x_*\) is nonnegative real. This preserves the frame condition and all moment moduli. There exist fixed \(u>0\) and \(\epsilon_0>0\) such that for \(x\) on the indicated segment supports with \(\epsilon\le\epsilon_0\), either
\[
             |z|\le 1-u\quad\text{or}\quad |\log z|\le\alpha,
                         \qquad z=(v\cdot x)/M .
\]
Otherwise, along a sequence with \(\epsilon\downarrow0,\ |z|\to1\), compactness and \(|v\cdot x|\le |x|\) give \(x\to x_*\) by uniqueness. The phase choice forces \(z\to1\), a contradiction.

Now fix \(\eta>0\) sufficiently small that \(C_p\eta<\min(\delta,-\tfrac12\log(1-u))\), taking \(0<u<1\). Finally fix \(\epsilon>0\) so small that \(\log(1+\epsilon/M)<c_p\eta/2\). In
\[
      I_N(v)-\sum_i b_i I_{N+s_i}(v)
              =\int z^N(1-\sum_i b_i z^{s_i})\,d\sigma_\epsilon
\]
the part with \(|z|\le1-u\) is exponentially small by the choice of \(\eta\). The other part is exponentially small by (361.4) and \(|z|\le1+\epsilon/M\). The total variation of the fixed measure costs only a constant. The sum on the left is exponentially small by (361.3) and the coefficient bound. This gives uniform exponential decay of \(|I_N(v)|\) over all frames for all large \(N\), contrary to (361.2). This proves the radius equality.

# Proposition 362. Endpoint persistence for exponentially concentrated angular functions

## statement

Let \(f_n\) be continuous on the real circle of period \(2\pi\), indexed by a subsequence tending to infinity. Assume
\[
 \limsup\|f_n\|_\infty^{1/n}\le1,\qquad
 \limsup\|f_n\|_{L^\infty(|t|\ge\alpha)}^{1/n}<1\quad(0<\alpha<\pi)
\]
using \(-\pi\le t\le\pi\). Suppose some integers \(\ell_n=O(n)\) satisfy
\[
                  |\widehat f_n(\ell_n)|^{1/n}\longrightarrow1 .
\]
Let \(\chi\ne0\) be a fixed finite complex measure on a proper closed arc. Lift to a real interval, writing \(a=\min\operatorname{supp}\chi\), \(b=\max\operatorname{supp}\chi\), \(b-a<2\pi\). Then on every open neighborhood of **either** endpoint \(\chi*f_n\) has sup norm with \(n\)-th root tending to one. This is circle convolution with \(\int f_n(t-u)\,d\chi(u)\).

## proof

Only the lower bound needs proof. Treat \(b\), passing to a further subsequence with exponential suppression in a neighborhood if the conclusion fails. Choose \(\alpha>0\) with \(b-a+2\alpha<2\pi\). On the real line set \(g_n=f_n{\bf1}_{[-\alpha,\alpha]}\). The discarded part is exponentially small in sup norm. The line convolution \(\chi*g_n\) is supported on \([a-\alpha,b+\alpha]\), injectively projected to the circle. Thus for some \(c,\tau>0\) it is \(O(e^{-cn})\) on \(t\ge b-\tau\). Its global norm is \(e^{o(n)}\) as an upper bound.

Use the transforms
\[
     P_n(z)=\int g_n(t)e^{-inzt}\,dt,\qquad
     Q(w)=\int e^{-iw(t-b)}\,d\chi(t).
\]
Then \(|Q|\le C\) in the upper half-plane, where \(C\ge1\). On some strip \(0<y=\Im z<h_0\) we have
\[
              |P_n(z) Q(nz)|\le \exp(o(n)-n\tau y) .                  \tag{362.1}
\]
Indeed integrate the line convolution with exponential centered at \(b\), using \(-c+\alpha y\le-\tau y\) for the suppressed part. All bounds are uniform in \(\Re z\). Also for any small \(\epsilon>0\), on a possibly thinner fixed strip \(|y|<h_\epsilon\),
\[
                 \log |P_n(z)|\le o(n)+n\epsilon |y| .                 \tag{362.2}
\]
Split at \(|t|=\epsilon\) and shrink the strip to absorb the fixed exponential loss on its complement. At \(x_n=\ell_n/n\) the logarithm is \(o(n)\) in both directions by the Fourier hypothesis and the exponentially small discarded part. Take \(x_n\to x_0\) along a subsequence.

For a fixed sufficiently small \(h>0\), (362.2) and the submean inequality on the disk of radius \(2h\) about \(x_n\) give
\[
        \int_{|z-x_n|<2h}\log^-|P_n(z)|\,dA
                \le 4\pi h^2(2n\epsilon h+o(n)).
\]
Take \(\epsilon<\tau/2000\) first, then fix \(2h<\min(h_\epsilon,h_0)\). For \(|z-(x_0+i h)|\le h/8\) the disk of radius \(h/4\) about \(z\) is in the preceding large disk eventually, with imaginary parts \(>h/2\). Average (362.1) in logarithms on the small disk and use the last integral bound. Submean for \(\log|Q(nz)|\) gives, for all large \(n\),
\[
                 \log(|Q(nz)|/C)\le -\tau h n/4
             \quad (|z-(x_0+i h)|\le h/8).
\]

Put \(z_0=x_0+i h\). Outside that disk in the upper half-plane the function
\[
                 G(z)=\log\left|\frac{z-\bar z_0}{z-z_0}\right|
\]
is positive harmonic, zero on the real axis and tending to zero at infinity. The last estimate and the bound by \(C\) imply
\[
                      \log(|Q(nz)|/C)\le -c_1 n G(z)
\]
there for some fixed \(c_1>0\), by comparison on the circle and the maximum principle, taking the outer radius to infinity for each \(n\). Evaluate at \(z=i y/n\) for fixed \(y>0\). Then \(n G(i y/n)\to 2h y/|z_0|^2\), so \(|Q(i y)|\le C e^{-c_2 y}\) for every \(y>0\), \(c_2>0\).

This contradicts the choice of endpoint even for a signed complex measure. Indeed integration of \(e^{-(z-b)y}Q(i y)\) over \(y>0\) continues the Cauchy transform \(\int (z-t)^{-1}\,d\chi(t)\) from \(\Re z>b\) to \(\Re z>b-c_2\). It agrees with that transform in both the upper and lower parts of this half-plane by analytic identity. The measure vanishes there, since the difference of the two transforms at heights \(\mp i\eta\), divided by \(2\pi i\), is convolution with the real Poisson kernel at height \(\eta\), converging weakly to \(\chi\) as \(\eta\downarrow0\). Reflection gives the other endpoint.

# Proposition 363. Both endpoint rotations of a true farthest continuation point survive every signed arc average

## statement

Take \(s,K,c,M\) as in Proposition 361 with unique farthest point \(x_*=c+M e\). Let \(R_t\) be rotation by \(t\) about a fixed axis through \(c\), in centered coordinates. Suppose \(e\) is not parallel to the axis. For the nonzero finite measure of Proposition 362 let
\[
            s_\chi(c+x)=\int s(c+R_{-t}x)\,d\chi(t)
\]
as an outgoing germ. Its smallest convex carrier contains **both** \(c+M R_a e\) and \(c+M R_b e\). In particular \(s_\chi\) is nonzero and its least exterior radius about \(c\) is \(M\). No symmetry of the wave or sign condition on the measure is imposed.

## proof

Fix \(R>M\), put \(D=R-M\) in this proof, and take the signed complex radial derivatives
\[
       f_n(\omega)=\frac{D^n}{n!}
                \left.\frac{d^n}{dr^n}s(c+r\omega)\right|_{r=R}.
\]
Then
\[
        \limsup\|f_n\|_{\infty}^{1/n}=1,\qquad
        \limsup\|f_n\|_{L^\infty(L)}^{1/n}<1
              \quad(L\subset S^2\setminus\{e\}\text{ compact}).        \tag{363.1}
\]
For the upper bounds cut off the field on a small neighborhood of \(K\) as in Proposition 361 to obtain an outgoing layer with smooth compact volume density there. The nearest complex radial root of the squared distance from \(c+(R+z)\omega\) to any real \(y\) has \(|z|=|c+R\omega-y|\), by the quadratic formula. The radial Taylor disk therefore reaches any radius strictly below \(\operatorname{dist}(c+R\omega,K)\), by decreasing the neighborhood. These estimates are uniform over compact sets of directions with strict margin. The distance is at least \(D\), and equality requires \(y=x_*\) and \(\omega=e\). Cauchy's estimates give the upper bounds.

If the global upper bound were strict, the radial Taylor series at \(R\) would converge uniformly in angle at some \(r_0\in(0,M)\). Each harmonic component there equals the outgoing radial continuation of its coefficient at \(R\), since the individual spherical Hankel functions are analytic at all positive radii. Those continued coefficients are bounded in angular \(L^2\) degree by degree by uniform convergence. Subtract the entire term \(E_F\) of Proposition 354. What remains in degree \(j\) is
\[
                   H_j\,r_0^{-j-1}(1+O_{r_0,k}(1/j)).
\]
Indeed in the series for \(Y_j^0(r_0)\) of that proposition every term of positive order has the first denominator factor \(1/2-j\) and all the remaining half-integer factors have modulus at least \(1/2\). This contradicts the exact radius in Proposition 361. Thus (363.1) holds.

Choose a subsequence and maximizing directions \(\omega_n\) giving root limit one. Then \(\omega_n\to e\). On this subsequence use the circle functions \(u_n(t)=f_n(R_t\omega_n)\). They are exponentially small off every neighborhood of zero by (363.1) because \(R_t e=e\) only at zero modulo \(2\pi\). Moreover on a fixed small complex strip \(|\Im t|\le\beta\) they are bounded by \(C A^n\) with finite \(A\). For this estimate take a single cutoff as before with positive clearance at \(R\). Compactness gives a common complex neighborhood of the real angles and a common positive radial disk free of kernel roots, so apply Cauchy's estimate on that smaller disk. The angular Fourier coefficients are bounded by \(C A^n e^{-\beta|\ell|}\) by shifting the contour. Their sum outside \(|\ell|\le C_0 n\) is exponentially small for fixed large \(C_0\), so \(u_n(0)\) forces at least one coefficient in this range to have root limit one upon choosing the largest there.

Now \(\chi*u_n\) is the corresponding normalized radial derivative of \(s_\chi\) at direction \(R_t\omega_n\). The rotated union of \(K\) over the support of \(\chi\), followed by convex hull, is a continuation carrier by integration off that compact set. In particular the least carrier lies inside the ball of radius \(M\), using the empty carrier for zero. If it missed \(c+M R_b e\), the same distance estimate as in (363.1) would give strict exponential suppression on a fixed neighborhood of \(b\) for all large \(n\). This violates Proposition 362. The proof at \(a\) is identical.

The restriction to endpoints matters. Take a monopole away from the rotation axis and take its derivative with respect to rotation of the pole. This outgoing dipole has the pole as its sole carrier point since the point singularity is nonremovable. Uniform integration of its rotations over a proper interval gives just the difference of the monopoles at the endpoints by the fundamental theorem of calculus. Their segment is a carrier missing the whole intermediate open circular arc. This example is for outgoing germs, with no physical hard-wall realization asserted. For a stationary tip even nonvanishing can fail for physical data. A ball with its center on the incident axis through \(c\), different from \(c\), has a rotationally invariant scattered germ about this axis and point carrier at the ball center by Proposition 224 and nonzero scattering. Every signed rotation measure of total mass zero around that axis annihilates it.
