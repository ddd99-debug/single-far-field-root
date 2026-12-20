# Angular exclusion even for nonrotational changes along a whole edge

This is a local-to-global test on true fields, independently of the spectral construction. No analyticity of the actual obstacles or global access by whole circles is required. It is motivated by the circular Taylor test of R788 and the local angular continuation question of R1989. Here the angle is a right angle. Only an explicit rate of approach to a local analytically rotational model is used, and the proof of propagation at that rate is given below.

## 1. A finite-jet restriction

Fix a circle of radius $a$ and a meridian coordinate pair $(v,u)$ where $v=r-a$ is outward radial displacement from the circle, $r$ the cylindrical radius and $u$ displacement along the axis. Write $\vartheta$ for the azimuth and $(v,u)=t(\cos\theta,\sin\theta)$ in each meridian. Assume a transverse exposed crossing of two actual walls on the whole circle, with their two angle functions for suitable rays given by
\[
        \theta=\pm\bigl(\pi/4+b t^2+c t^3+e t^4\bigr)+O(t^5).             \tag{R1}
\]
Here $b,c,e$ are real constants independent of $\vartheta$. The physical sheets may have arbitrary higher jets. The rays need not face the unbounded fluid; the Taylor argument uses complete smooth curves on each wall through the circle. We keep the frequency $k>0$ and coefficient-one prescribed plane.

If the full complex far fields agree, then by exterior uniqueness and continuation, the two total fields agree in the exposed wedge. In a small neighborhood of the circle their one-sided jets coincide at every edge point, by taking limits from that wedge. With $U$ denoting these jets, put $F=\sqrt r\,U$. Its meridian Taylor sections have smooth periodic coefficients and vanish to the appropriate orders on the two walls. The equation for the $l$-th Fourier component of the jets is
\[
   (\partial_v^2+\partial_u^2+V_l(v))F_l=0,\qquad
   V_l(v)=k^2+\frac{d_l}{(a+v)^2},\qquad d_l=\tfrac14-l^2.               \tag{R2}
\]
When the walls are not rotational, only the finite jet identities with angle coefficients independent of $\vartheta$ separate directly.

First suppose the two wall angle functions are rotational to **all** Taylor orders, with (R1). For each $l$ either the entire transverse jet is zero or its first nonzero degree $m$ is even and at least 2, and
\[
        2(m+1)(m+3)e
            =b k^2+d_l\left(\frac{b}{a^2}+\frac{1}{4a^4}\right).          \tag{R3}
\]
If only (R1) is assumed, (R3) still holds for all nonzero angular coefficients of the globally first nonzero transverse degree. It need not apply separately to modes whose first degree is later when the higher wall jets mix frequencies. The latter distinction matters when using this test.

To prove these claims put $x=\theta-\pi/4$, $s=(-1)^{m/2}$ and normalize the nonzero harmonic polynomial of degree $m$ to angular factor $H_m(x)=\sin(mx)$. Harmonicity at its leading degree and zeros at $0,-\pi/2$ give precisely the restrictions on $m$. Let $H_j$ be the angular factors at degrees $j$ and $V_j^*$ the coefficients of $v^j$ in $V_l(v)$. The degree $m+1$ factor is zero, since it is harmonic with odd degree and zero boundary traces. The equation and the positive-side trace yield
\[
 H_{m+2}=-\frac{V_0^*}{4(m+1)}\sin(mx)
            -mb\cos((m+2)x)+D\sin((m+2)x),
\]
with $D$ free. At degree $m+4$ the trace values at the endpoints are
\[
 H_{m+4}(0)=-me-b H_{m+2}'(0),\qquad
 H_{m+4}(-\pi/2)=sme+b H_{m+2}'(-\pi/2).
\]
There is no term from $H_m''$ because the endpoints are zeros. The coefficient $c$ multiplies only the vanishing $H_{m+1}'$. The equation at the same degree is
\[
 H_{m+4}''+(m+4)^2H_{m+4}
   =-V_0^* H_{m+2}-V_2^*\cos^2(x+\pi/4)\sin(mx).
\]
Testing on $[-\pi/2,0]$ against $\sin((m+4)x)$ gives the left side
$(m+4)[2me-mb V_0^*/(2(m+1))]$, with cancellation of $D$. The two relevant integrals are
\[
 \int\sin((m+4)x)\cos((m+2)x)=-\frac{m+4}{2(m+3)},\qquad
 \int\sin((m+4)x)\cos^2(x+\pi/4)\sin(mx)
                =-\frac{m(m+4)}{12(m+1)(m+3)} .
\]
Both follow by product-to-sum identities, using $\cos^2(x+\pi/4)=(1-\sin 2x)/2$. The equation reduces to $2(m+1)(m+3)e=b V_0^*+V_2^*/12$. Substitution gives (R3). If only (R1) holds, taking the very first nonzero order along the circle ensures no unprescribed term of higher wall order enters through degree $m+4$.

## 2. From vanishing jets to an absent angular mode

Here is the additional hypothesis on the contact rate. On the whole circle suppose each wall near the circle is a smooth graph over an analytic surface of revolution about the circle axis, with the same circle and tangent planes. Assume in the meridian, in a graph coordinate $s$ along that reference curve with $s=0$ on the edge, the displacement is bounded by
\[
                  C\exp(-c_0/|s|^p),\qquad c_0>0.                      \tag{R4}
\]
We use the graph convention of changing one meridian coordinate, preserving the azimuth. For a smooth normal graph this is obtained by changing coordinates and the constants. We prove that any angular jet identically zero in (R2) gives an actually zero angular mode on a common open circular fluid patch whenever
\[
 p\ge 2/3 \quad\text{for both walls},\qquad\text{or}\qquad
 p\ge 1 \quad\text{for one wall}.                                     \tag{R5}
\]
For the single-wall propagation claim the other wall need not satisfy (R4); to apply (R3) mode by mode one must separately require both sets of jets to be rotational to all orders. The angular separation in the argument concerns only local rotations where every angle is in the fluid. It does not assert that rotations connect the patch to infinity.

**Flattening one boundary.** All fixed derivatives of the displacement on a smaller chart have bounds of the form (R4), with possibly decreased exponent coefficient $c_0$ and the same $p$. For the finitely many derivatives actually needed, the assertion follows successively by a first-difference estimate with step $\exp(-c_1/|s|^p)$ on a slightly larger interval, with $c_1$ small compared with $c_0$. Taylor's error for the first derivative is bounded by the step times a bounded second derivative. Repeat for partial derivatives using the bounded higher derivatives on the compact chart. At any step intervals of this size around $s$ stay within $[|s|/2,2|s|]$ in absolute value. Equivalence of transverse radial distance and $|s|$ on the wall is uniform.

Map the analytic meridian boundary to the true one, preserving the angle, by adding this graph difference at each graph coordinate $s$ also in a fixed short transverse strip. Use the identity along the circle. This is a local smooth diffeomorphism by the vanishing jets. It differs from the identity with derivatives through order two bounded by $C\exp(-c_2/t^p)$ at meridian distance $t$ from the edge, since $|s|\le Ct$. Pull back the true smooth solution from its own exterior and multiply by $\sqrt r$ in the unperturbed coordinates. The result has zero boundary trace and solves the unperturbed equation with a right side bounded by $C\exp(-c_3/t^p)$: all derivatives of the true field needed through order two are bounded and the pulled back coefficients differ only by the indicated amounts. The same statement applies to a single Fourier coefficient in the fixed angle, now with the meridian equation (R2). The pulled-back jets and original jets agree, so the selected coefficient is flat at zero.

The model meridian boundary is analytic. A regular real analytic parametrization as a complex curve extends holomorphically to a complex disk with nonvanishing derivative and local holomorphic inverse. Using that coordinate and orienting it toward the fluid half gives a half disk with flat diameter. Multiplication by the squared conformal scale changes the bounded potential and constants but not the decay exponent. Denote by $z$ this complex coordinate and by $h$ the flat coefficient there. We have on a fixed small upper half disk
\[
  (\Delta+q)h=f,\qquad |q|\le C,\qquad |f(z)|\le C\exp(-c_4/|z|^p),
  \qquad h=0\quad\text{on the diameter}.
\]
The constants may depend on the chosen angular mode.

**Weighted radial estimate.** Write $\tau=\log|z|$, $\gamma=\arg z\in(0,\pi)$. Let $\chi$ be a radial cutoff identically one near zero and compactly supported inside the disk radius. In $L^2(d\tau\,d\gamma)$, for any large positive half-integer $\lambda=N+1/2$ one has
\[
 \tfrac12\lambda\|e^{-\lambda\tau}\chi h\|_2
 \ \le\ \|e^{-\lambda\tau}(\partial_\tau^2+\partial_\gamma^2)(\chi h)\|_2 .
\]
Indeed Fourier transform in $\tau$ and the sine basis in $\gamma$ give the conjugated symbol $(\lambda+i\xi)^2-n^2$, whose modulus is at least $|\lambda^2-n^2|\ge\lambda/2$. The sine expansion uses the zero trace. For each fixed $\lambda$ the flat jets allow truncation as $\tau\to-\infty$ without any surviving cutoff error. The term $|z|^2q$ is absorbed for large $\lambda$. Derivatives of the cutoff have support separated from zero. Using
\[
 \sup_{r>0} r^{-\lambda}\exp(-c_4/r^p)
              =(\lambda/(e p c_4))^{\lambda/p}
\]
and the $L^2(d\tau\,d\gamma)$ norm of $|z|^2$ in the disk yields
\[
 \|h\|_{L^2(d\tau\,d\gamma;\, |z|<r)}
                \le C(C_1 r\lambda^{1/p})^\lambda .
\]
For each small $r$ choose a half-integer within one of $\delta r^{-p}$ with $\delta>0$ sufficiently small. This gives a bound $C\exp(-c_5/r^p)$. It also bounds the ordinary area norm, and a comparable estimate holds in the original meridian chart.

**Passing back to an actual homogeneous sector.** On the side of the *analytic* model boundary which lies in the true fluid for every angle, at a distance at least $c' t^2$ from that boundary, the original angular coefficient differs from its pullback by at most $C\exp(-c_6/t^p)$. The short graph segment between the two evaluation points lies inside the true own exterior and the gradients there are uniformly bounded. In particular the coefficient $U_l$ formed from $\sqrt r\,U$ at these unperturbed coordinates has the above area norm bound in every subregion with that margin. On any ball of radius a sufficiently small multiple of $t^2$ that retains such a margin, interior estimates for (R2) give
\[
                |U_l|+|\nabla U_l|\le C\exp(-c_7/t^p)                \tag{R6}
\]
at its center. The fixed power cost of rescaling the ball is absorbed by decreasing $c_7$. These fields are homogeneous solutions of (R2) wherever whole circles stay in the own fluid.

For one qualifying wall take the open tangent half-plane of its fluid as the ideal sector of opening $\beta=\pi$. For two qualifying walls use instead the union of the two open tangent fluid half-planes, a sector of opening $\beta=3\pi/2$. The two solutions coincide on their fluid overlap in the tube by exposure, so the Fourier coefficient is consistent and solves (R2) wherever at least one full circular fluid patch is present. We now exhibit a fixed meridian open set where (R6) holds, with width sufficient also at the equality in (R5).

Using a rotation of complex meridian coordinates let $\zeta$ be the coordinate of a point of the ideal sector, with $0<\arg\zeta<\beta$. Map it to the upper half-plane by $w=\zeta^\alpha$, $\alpha=\pi/\beta$. Take a small disk $|w-iD|<D$ tangent at the origin. In its preimage $|\zeta|=t$ satisfies
\[
       \sin(\alpha\arg\zeta)>t^\alpha/(2D).
\]
The meridian distance in the normal direction to at least one of the two tangent lines, on that wall's fluid side, is bounded below by $c t^{1+\alpha}/D$. Indeed for the union of half-planes the maximum of their two signed angular normal components is positive inside the sector and vanishes simply at either endpoint, so it bounds a positive multiple of the displayed sine. This also works for a single half-plane. The charted surfaces deviate from the tangent lines by at most $C t^2$. Since $\alpha\le1$, taking $D$ sufficiently small gives a margin of at least $c't^2$ throughout the preimage, also on balls of a sufficiently small constant times $t^2$. Thus (R6) holds there. The geometry of this disk can be fixed independently of $l$, even though estimates may initially hold on a smaller disk depending on $l$. In the latter case analytic continuation within the larger common patch suffices.

**Exclusion of flat modes.** Take one real component of $U_l$ and divide by a positive solution of (R2) depending just on $v$, with Cauchy values $1,0$ at $v=0$, on a sufficiently small neighborhood. Its quotient $g$ is real and satisfies $\Delta g+B\cdot\nabla g=0$ with bounded real $B$. For $G=\partial_{\Re\zeta}g-i\partial_{\Im\zeta}g$ this gives $|\partial_{\bar\zeta}G|\le C|G|$. Here and below complex derivatives use the conventional factor $1/2$. Set $a_0=(\partial_{\bar\zeta}G)/G$ away from zeros, zero at zeros and outside the bounded preimage. The Cauchy transform
\[
      b_0(\zeta)=\frac1\pi\int \frac{a_0(z)}{\zeta-z}\,d\mathrm{area}(z)
\]
is bounded and continuous by local integrability and translation continuity of the kernel. It satisfies $\partial_{\bar\zeta}b_0=a_0$ in distributions by the fundamental solution of the Cauchy–Riemann operator. Therefore $H=e^{-b_0}G$ is holomorphic in the preimage. For example mollify $b_0$ on compact interior sets; the functions converge uniformly and their $\bar\partial$ derivatives converge in $L^1$ there, proving the assertion by distributional differentiation.

Now $H(w^{1/\alpha})$ is holomorphic on the tangent disk and bounded by $C\exp(-c|w|^{-p/\alpha})$ by (R6). This function is identically zero when $p/\alpha\ge1$. Indeed after factoring out any finite-order zero at the disk center, the log modulus average on circles about that center is bounded below by the finite log modulus at the center. But the displayed upper bound forces the averages to tend to $-\infty$ as the circles tend to the boundary, by the nonintegrable power at the point of tangency (or Fatou's lemma). The removed factor costs a bounded amount on circles near the boundary. Thus $\nabla g=0$, and (R6) gives $g=0$. Apply this to both real components and then use interior continuation of the homogeneous equation on the common projected patch. This proves (R5), including both endpoint exponents.

## 3. Consequences for physical far fields

Assume the exposed crossing and (R1), with both angle functions rotational to all orders. Impose (R4) at the rates of (R5), in the applicable one-wall or two-wall version. Suppose the integer relation (R3) admits only finitely many possible $|l|$ for even $m\ge2$. Then for any incident direction **not parallel** to the circle axis equality of the full far fields is impossible. If zero is not among the possible $|l|$, it is impossible for **every** direction.

Indeed all other angular modes vanish on one common open patch by the preceding proof. Denote the infinitesimal angular rotation about the circle axis by $L$. If the finite set is $J$, the operator $\prod_{j\in J}(L^2+j^2)$ annihilates the true field locally by its Fourier series (the empty product denotes the identity). This commutes with the Helmholtz equation, so annihilation holds throughout the connected own exterior. If $0\notin J$, evaluation on the axis sufficiently far away gives zero field there since $L$ vanishes on that line and the constant coefficient of the polynomial is nonzero. This contradicts the unit plane and scattered decay. For nonparallel incidence choose a ray along which $L(d\cdot x)$ grows linearly with distance. The highest differentiated plane term has size comparable to distance to power $2|J|$, while all lower terms have one fewer power by the product rule. Derivatives of the scattered wave to every fixed order are $O(1/|x|)$ at infinity by the fixed-sphere outgoing representation, so its entire operator image is also lower order. This is a contradiction. In the two-wall case the common meridian patch used to exclude the Fourier coefficients can be continued in the local union sector to an open subset of the chosen own exterior, since both physical solutions agree in the local open overlap. Alternatively restrict the tangent disk preimage to a smaller open two-sided-overlap sector before applying the polynomial.

In particular if $e>0$ and $b/a^2+1/(4a^4)>0$ then the possible pairs $(m,|l|)$ are finite because the two unbounded positive and negative quadratic terms in (R3) go in opposite directions. No claim is made for contact that is flat but slower than the stated rates, for variable nonrotational leading jets or for general crossing angles.

## 4. Application to the whole-band local center

For the local pair of §1 of the whole-band construction choose $k=1$ and a fixed $\chi$ supported in $0\le t\le t_*<1$. Its angular functions have precisely the form (R1) with higher terms independent of the azimuth. To check the expansion, $W_a$ is even in $u$, and both graphs pass through the angles $\pm\pi/4$ in the $(v,u)$ plane. The cubic homogeneous polynomial is zero. This follows from the ODE for $F_t$: the two $F_t$ terms have the same value and first derivative at zero, and $F_t'''(0)$ is independent of $t$, while $\cos(tu)$ has no odd powers. Thus the first possible angular shift is of order two. The limiting coefficient is
\[
         \lim_{a\to\infty} b
           =\frac{\int_0^{t_*}\chi(t)(1-t^2)\,dt}
                   {24\int_0^{t_*}\chi(t)\,dt}>0 .
\]
Indeed at $a=\infty$ the fourth-order polynomial in $W_\infty(u,v)$ restricted to $v=u$ is $-u^4\int\chi(t)(1-t^2)dt/6$, by expanding the two cosine products. Consequently the branch in the first quadrant has $v=u-\mu u^3/6+O(u^4)$ with $\mu=\int\chi(t)(1-t^2)dt/\int\chi(t)dt$. The polar angle then changes by $\mu t_{\rm rad}^2/24$ to leading order in the meridian radius $t_{\rm rad}$. The finite-$a$ jets converge by the local ODE expansion.

The local modes already constructed have $m=2$, $|l|=1$. Consequently the necessary Taylor relation on this analytic model gives, exactly,
\[
       30e=b-\tfrac34 D,\qquad D=b/a^2+1/(4a^4).
\]
For all sufficiently large $a$, both $D$ and $e$ are positive, and $70 e>b+D/4$. Thus (R3) has no solutions for $m\ge4$, and for $m=2$ it admits exactly $|l|=1$. It follows that the angular exclusion prohibits physical matching at this corner, independently of the geometry outside the collar or the rest of the spectrum. This also holds after arbitrary smooth changes satisfying (R4) at the rates of (R5), provided both sets of angle jets are retained to all orders. In particular the two real germs solving every local paired derivative identity do not remove the physical obstruction. The argument uses the real incoming plane at infinity only at the last step and makes no identification of hidden common fluids.

This conclusion about the model is separate from the spectral construction. In particular it survives changing all of the plateau and both wall faces outside a small collar, without requiring any reflection symmetry or prescribed mode shape there. The geometric parametrization of the test uses the whole circle, not a curve segment.

## 5. Sparse resonance and continuation over a nonrotational exterior

The finite-index condition in §3 can be replaced by zero counting density. This extends the angular continuation argument of R1989 to the actual local Fourier support resulting from §2. We give the details because a circular projection cannot simply be continued to infinity through projected material.

Let $U$ be a physical field in a connected own exterior and suppose its absolute angular frequency support on one interior full-circular open patch is contained in $J\subset\mathbb N_0$, with
\[
         d_N=\#(J\cap[1,N])=o(N).
\]
Then a unit plane not parallel to the circle axis is impossible. A parallel unit plane is also impossible if $0\notin J$.

Use the differential polynomial
\[
          T_N=L^\epsilon
             \prod_{\substack{j\in J\\1\le j\le N}}
                   (1+L^2/j^2),\qquad \epsilon=\mathbf 1_{0\in J}.
\]
On a smaller full circular patch, the Fourier coefficients of $U$ are $O(e^{-\delta |l|})$ for some $\delta>0$, uniformly in the two meridian coordinates, by real analyticity on a compact subset and continuation of the angle to a narrow complex strip. All terms with $|l|\le N$ disappear. For $n=|l|>N$, the product multiplier without $L^\epsilon$ is bounded by
\[
 \frac{n^{2d_N}}{(d_N!)^2}
   \le \exp\left(2d_N\log(en/d_N)\right)=\exp(o(1)n)
\]
uniformly for $n>N$ since $x\log(e/x)\to0$ as $x\downarrow0$. The empty product is one. Hence $|T_N U|\le C e^{-\delta N/2}$ on that patch for large $N$.

On any compact subset of the own exterior, real analyticity along joint local rotations gives $|L^j U|\le C^{j+1}j!$ by Cauchy's estimate, since each short rotation of any point of the compact subset stays in the exterior. Expand the polynomial into subsets. Every subset of size $h$ contributes a denominator at least $(h!)^2$. Thus the magnitude is bounded by
\[
 \sum_{h=0}^{d_N}\binom{d_N}{h}\frac{C^{2h+\epsilon+1}(2h+\epsilon)!}{(h!)^2}
                \le C_1^{d_N+1}=\exp(o(N)).
\]
The fields $e^{k s}T_N U(x)$, with $s$ one extra real variable, are harmonic on the product of the exterior with $\mathbb R$ by commutation. They consequently decay exponentially in $N$ on every fixed compact subset. To see this, the squared $L^2$ ball mean of a harmonic field about a point is log-convex in the log radius: expand in homogeneous harmonic polynomials on an enclosing ball and use orthogonality to obtain a nonnegative sum of powers. Interpolate the mean between a small ball with exponential decay and an enclosing ball with subexponential growth to obtain exponential decay on an intermediate ball, and use the mean-value estimate on a slightly smaller one. Any fixed path in the connected product domain admits a finite chain of such balls. Compactness permits finitely many such arguments, so the final exponent may decrease but stays positive.

Fix any positive $n_0\notin J$. At any full circle sufficiently far out, the Fourier coefficient at $n_0$ of $T_N U$ tends to zero. Its multiplier there converges to a nonzero limit by convergence of $\sum j^{-2}$, so the $n_0$ coefficient of $U$ vanishes on every such circle. For oblique incidence relative to this axis, take circles of fixed small radius $r>0$ whose axial displacement goes to infinity. The plane's coefficient there has constant nonzero modulus. In fact the leading term in the coefficient of $\exp(ikr|d_\perp|\cos(\vartheta-\vartheta_0))$ as $r\to0$ is
\[
       e^{-i n_0\vartheta_0}\frac{(ik r |d_\perp|/2)^{n_0}}{n_0!},
\]
where $d_\perp\ne0$ is the transverse projection. The scattered term decays to zero, a contradiction. If $0\notin J$, the same argument uses the constant multiplier one at zero and the nonzero constant plane coefficient for axial incidence.

## 6. Arithmetic of the resonance and the two-circle test

Retain the hypotheses of §3 apart from finiteness. Define
\[
 D=b/a^2+1/(4a^4).
\]
If $D\ne0$, the necessary relation (R3) reads
\[
      l^2=A(m+2)^2+B,\qquad
      A=-2e/D,\qquad B=\tfrac14+bk^2/D-A.                             \tag{R7}
\]
For $A\le0$ there are at most finitely many absolute indices. For $A>0$ and $B\ne0$ they have counting density zero. Indeed writing $q=m+2$, the positive indices satisfy $l=\sqrt A q+O(1/q)$. If infinitely many pairs of arbitrarily large admissible $q$ have positive gaps bounded by some fixed number, a fixed gap $h>0$ repeats infinitely. Subtracting shows that $\sqrt A h$ is an integer, so $\sqrt A$ is rational. But then the estimate forces $l=\sqrt A q$ for all sufficiently large admissible $q$, contradicting $B\ne0$. Thus the gaps in $q$ tend to infinity, and the counting density is zero also for $l$. By §5, nonaxial physical incidence is excluded in each of these cases. When $D=0$ the necessary equality becomes $2(m+1)(m+3)e=-k^2/(4a^2)$, which either fails at all even $m\ge2$ or fixes one possible degree independent of the angular index. The latter case is not decided by (R3).

Consider $A>0$, $B=0$ and put $\nu=\sqrt A$. Nonempty support requires rational $\nu$ and all the possible absolute indices belong to $2\nu\mathbb Z\cap\mathbb Z$. On the half-turn torus suppose the right seam is the circle $y=0$, $(x-L)^2+z^2=a^2$ with $L>a$, the positive radial side is common exposed fluid, and
\[
   y=0,\quad x\ge L,\quad (x-L)^2+z^2>a^2
   \quad\Longrightarrow\quad (x,y,z)\in G_A.                          \tag{R8}
\]
Only this exit condition and the circle geometry will be needed in addition to the preceding assumptions. The torus radial graph with equal radius $a$ along $y=0$ satisfies (R8). Use the incidence $d=e_z$. If the reduced numerator $h$ of $2\nu$ is greater than one, the angular support is contained in $h\mathbb Z$. Thus on a full circular patch $U_A$ is invariant under rotation by $2\pi/h$ about the seam axis. In the local argument of §2 the patch may be continued to and chosen near $u=0,\ v>0$. Continue the identity along the rays in (R8) with azimuths $-\pi/h,+\pi/h$ measured from $+x$ toward $+z$. More explicitly, compare $U_A$ with its pullback by the rotation in the intersection of their two exteriors. Both evaluations lie in $G_A$ along the whole first ray, so the connected component starting at the patch reaches infinity. This would force
\[
      e^{ik r\sin(\pi/h)}-e^{-ik r\sin(\pi/h)}=O(r^{-1})
\]
for every sufficiently large $r$, which is impossible.

In particular **every $b>0$ is excluded under (R8)**, for all $c,e$ and independent of spectral multiplicity. Indeed $D>0$ and the only remaining possibility $A>0$, $B=0$ forces $\nu^2=1/4+bk^2/D>1/4$, hence $2\nu>1$ and the reduced numerator is greater than one. This uses neither the reflection $S$ nor an assumption that the true local pair has prescribed azimuthal phases.

There are two ways to include the equality case $b=0$. Then $D>0$ and the exceptional arithmetic case is $\nu=1/2$. More generally the two arguments below also cover any remaining $\nu=1/(2j)$ with $j$ odd.

* If $Y:(x,y,z)\mapsto (x,-y,z)$ exchanges $A$ and $B$, the physical fields are $Y$ pullbacks by invariance of the incident wave and the outgoing condition. Thus the common jets are even in $u$ on the seam. This applies when the half-turn exchanges the obstacles and $S:(x,y,z)\mapsto(-x,y,z)$ preserves each. The leading sine polynomial in §1 has $u$-reflection parity $-(-1)^{m/2}$, so $m\equiv 2\bmod 4$. Since $m+2=2j|l|$, all indices are even. The preceding rotation argument applies with $h=2$.

* Without this global reflection, assume instead that the two **reference** meridian graphs are interchanged by $Y$, and the two true walls satisfy (R4) with $p\ge2/3$. Assume (R8) also for $B$. The walls may break the local reflection by the allowed nonrotational displacements. In this case the two formally rotational meridian branches are interchanged at every jet order. For each $l$, its jet and its reflection separately solve (R2) with zero traces to all orders. Any nonzero jet of frequency $l$ has the unique leading degree $m=2j|l|-2$ and reflection parity at that degree $(-1)^l$ since $j$ is odd. Subtracting $(-1)^l$ times the reflected jet cancels that degree, and a later leading degree is impossible by (R7). Thus the parity is valid to all orders. Equivalently the common jets are invariant under central inversion $J_0:(x,y,z)\mapsto(2L-x,-y,-z)$, which rotates the azimuth by $\pi$ and reverses $u$.

  We justify promoting this last equality of jets to equality of fields, since the genuine walls need not coincide after inversion. Compare $U_A$ and $U_B\circ J_0$ near the $A$ model face. Their graphs over that same analytic reference differ from it by (R4), and their fluid sides coincide in the model. Pull back each to the model separately as in §2. The difference has zero trace, flat jets, and exponentially small right side of the same form. Thus every angular coefficient obeys the weighted radial estimate, and in the safe sector along that face the *unpulled* physical difference solves (R2) after Fourier projection with (R6), since every point used lies on the fluid side of both evaluations. Do the same for $U_B-U_A\circ J_0$ along the other model face. On the safe overlap the two differences agree by exposure both at the point and at its inverted point. Consequently the proof on the union sector in §2 applies unchanged, giving zero angular coefficients for the local difference on a common patch. Fourier uniqueness now gives $U_A=U_B\circ J_0$ near $u=0,\ v>0$ for all azimuths. Along $x=L$, $y=0$, $z>a$ and its image $z<-a$, (R8) for the two walls permits continuing this identity to infinity. It forces $e^{ikz}-e^{-ikz}=O(z^{-1})$, again impossible.

The arithmetic tests leave, among others, possible exceptional negative $b$ with $D=0$, or $D>0$ and $\nu=1/(2j)$ for even $j$ when (R7) has $B=0$. They supply no automatic exclusion for slower flat contacts or walls with genuinely nonrotational jets. The spectral tunings of the two constructions are not used in §§5–6.

## 7. Actual discrete local symmetry and nonrotational smooth jets

There is another way to pass to a physical obstruction. It requires no quantitative flatness and allows angularly varying higher jets. Keep the circle, exterior rays and exit (R8), the incidence $e^{ikz}$ and the order-four angular formula (R1). Assume one of the following rigid motions $T$ maps the local $A$ face and its own exterior side to themselves on a whole collar of that circle and preserves the jets of the other face there to all orders. No global invariance of either obstacle is required.

1. If $T:(x,y,z)\mapsto(2L-x,y,-z)$ and every index allowed by (R3) has the same parity, there is no matching.
2. If $T:(x,y,z)\mapsto(x,y,-z)$ and the real dimension bound
\[
   N_*=\sum_{\substack{m\ \mathrm{even}\ge2,\ j\ge0\\
                    (m,j)\ \mathrm{satisfies\ (R3)}}}
                        (2-\mathbf1_{j=0})\le 2
\]
holds, there is no matching.

Here the second alternative works as well with the first rigid motion under the dimension bound. In particular, in §4 the only possible pair is $(2,1)$, and (R1) alone with the stated discrete symmetry of the higher jets suffices under either alternative. In these statements the two higher jets may have mirror symmetry with genuinely nonrotational coefficients.

**Boundary strong uniqueness used below.** A smooth Helmholtz solution with zero trace on a smooth face and flat at a point of that face is zero locally on its fluid side. Here is an energy proof. Lift a real component to a harmonic field by multiplication by $e^{ks}$ in an additional real variable. Straighten the boundary in smooth normal coordinates orthonormal at the point. The divergence-form equation has smooth symmetric real uniformly positive matrix up to the boundary, equal to the identity at the point, with zero mixed normal-tangent entries at the flattened boundary. Extend the field oddly, the diagonal blocks evenly and the mixed entries oddly. The matrix $M$ is Lipschitz, and the extended field $h$ solves $\operatorname{div}(M\nabla h)=0$ weakly, since the conormal derivatives match on both sides. The field is piecewise smooth with continuous first derivatives by the zero trace.

For a ball centered at this point in dimension $n=4$, put
\[
 \mu=\frac{x\cdot Mx}{|x|^2},\quad X=\frac{Mx}{\mu},\quad
 H(r)=\int_{\partial B_r}\mu h^2,\qquad D(r)=\int_{B_r}\nabla h\cdot M\nabla h.
\]
Then $\mu=1+O(r)$, $|\nabla\mu|=O(1)$, $X=x+O(r^2)$, $\nabla X=I+O(r)$, and $X\cdot n_r=r$ on the sphere with outer normal $n_r$. Write $g=n_r\cdot M\nabla h$. Integration by parts gives $D=\int_{\partial B_r} h g$. For almost every small $r$,
\[
 H'=\frac{n-1}{r}H+2D+O(H),\qquad
 D'=\frac{n-2}{r}D+2\int_{\partial B_r}\frac{g^2}{\mu}+O(D).
\]
Indeed in differentiating $H$ replace $\mu\partial_r h$ by $g$ minus $(Mn_r-\mu n_r)\cdot\nabla h$. The subtracted vector coefficient is tangent with bounded tangential divergence, since $M-I=O(r)$, so its integral against $h$ after tangential integration by parts is $O(H)$. The second identity follows by integrating the divergence of
\[
          (\nabla h\cdot M\nabla h) X-2(X\cdot\nabla h)M\nabla h .
\]
The interior terms equal $(n-2)\nabla h\cdot M\nabla h+O(r)|\nabla h|^2$ by cancellation of the second derivatives. The boundary terms are $rD'-2r\int_{\partial B_r}g^2/\mu$. Both integrations may be done on the two half balls, with no surviving interface term.

If $H$ vanishes at any small radius then the energy identity gives zero field in that ball. Otherwise $N=rD/H$ satisfies $N'\ge-CN$ by Cauchy–Schwarz, so $N$ is bounded above towards zero. The formula for $H'$ then implies $H(r)\ge c r^{C'}$, contradicting flatness. This proves the boundary assertion for each component.

**Projection argument.** A common jet in this paragraph is the full Taylor jet of $\sqrt r$ times a solution at the circle, satisfying the equation and both formal Dirichlet traces. The two rigid motions preserve this real vector space under pullback, by the jet hypothesis. On its filtration by order of vanishing, the first nonzero homogeneous meridian polynomial at any order $m$ has coefficients only at indices allowed by (R3) at that $m$, using the first-degree assertion of §1, not an angular separation at every subsequent order. For a fixed $m$ this gives at most one real dimension per zero index and two per positive absolute index by the sine-polynomial calculation. Thus if $N_*$ is finite the entire space has dimension at most $N_*$: map successive kernels to their degree-$m$ coefficients up through the last admissible degree. A jet in the final kernel would have no possible first nonzero degree.

In case 1 take the sum or difference of the physical jet and its pullback to project onto the missing parity. A nonzero projected jet would have a first degree with some allowed angular index of that missing parity, impossible. The corresponding sum or difference of the physical fields on the own side has zero Dirichlet trace on the same actual smooth wall. Boundary strong uniqueness therefore gives $U_A\circ T=\pm U_A$ locally. The identity continues along $x=L,\ y=0,\ z>a$ by (R8). Neither sign is consistent with the two plane values $e^{\mp ikz}$ and scattered decay at infinity.

In case 2 the real and imaginary jets of $U_A$ (with the same common factor $\sqrt r$ understood) are independent. A real combination with zero jet would vanish by boundary strong uniqueness, then throughout $G_A$, contradicting the corresponding nonzero sine/cosine combination at infinity. They therefore span the real jet space. Applying the same uniqueness at the wall to the pullback yields constants $\alpha,\beta\in\mathbb C$ such that
\[
                 U_A\circ T=\alpha U_A+\beta\overline{U_A}
\]
locally. By (R8) the common component of the exteriors of $A,T^{-1}A$ reached along the positive $z$ ray just used contains the whole far end. The plane terms force $\alpha=0,\ \beta=1$ on that ray. The scattered wave $v_A\circ T$ is outgoing under this rigid motion, while $\overline{v_A}$ is incoming. Equality on the whole end forces both far-field coefficients to vanish by their opposite radial phases, and the exterior uniqueness lemma gives $v_A=0$ there. Continuation in $G_A$ contradicts the nonzero plane on the complete wall. This uses no observation at a second incident direction.

These tests explain a possible failure of symmetry-based seam tuning when applied to actual paired solutions. They do not turn the local chamber germs into global chamber modes.
