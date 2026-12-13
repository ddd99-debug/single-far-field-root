# Only the polar case can survive two stationary phases at the vertex of a wall

## Statement

Use the hypotheses, notation and two signs in the Appendix. Assume also that the \(B_{ph}\) are real. In particular \(H=B_{0m}\) is nonzero, \(\gamma=2m+1\), \(P(v)=(d\cdot v)H(v)^2\), and the two analytic sums meet their actual incident plane conditions on the lift. Consider the first angular equation of the lift at \(r=0\), namely
\[
        f_0(\omega)=\sum_{p+h=m} B_{ph}(\omega),\qquad
            \omega\cdot\omega=1 .
\]
Only the second of the following alternatives can hold as polynomial identities on this complex unit quadric:
\[
 \begin{array}{ll}
   f_0(\omega)=C\displaystyle\prod_{j=1}^m (e_j\cdot\omega),
         &e_j\in S^2,\ e_j\perp d,\\[4pt]
   f_0(\omega)=C (d\cdot\omega-1)^j(d\cdot\omega+1)^{m-j},
         &0\le j\le m .
 \end{array}                                                         \tag{1}
\]
Here \(C\) is nonzero real. In the first alternative the multiset of complex projective null zeros of \(P\) is preserved by reflection in each of the indicated real meridian planes. The second requires \(H(v)\) proportional to \((d\cdot v)^m\) on the null cone. In particular this is a condition on a homogeneous term of a lifted equation and does not assume the actual real wall contains planar patches.

## Proof

Use the directional and angular mean estimates in the Appendix. We give details of the angular geometry and the degenerate stationary case. Work in an orthonormal real frame with \(d=e_3\). The first angular equation is nonconstant because its degree-\(m\) spherical harmonic is nonzero. Consider any irreducible complex curve of its zeros on the smooth affine quadric. At each point \(\omega\) there is a convergent Puiseux arc \(\omega(t)\) with \(\omega(0)=\omega,\ F(t\omega(t),t)=0\). Indeed divide by \(t^m\) and restrict to a complex disk through \(\omega\) in the quadric on which \(f_0\) has an isolated zero there. Weierstrass preparation and the convergent plane curve parametrization theorem give the claim. One can choose bounded Puiseux lifts \(p(t),q(t)\) with \(\omega(t)=V(p(t))+V(q(t))\): decompose the unit vector into halves plus and minus \(i/2\) times a locally holomorphic perpendicular unit vector, then lift the two nonzero null vectors by local square roots. We reserve \(s\) for the projective coordinate on the spinor line.

### The angular rational function

Write
\[
       v(s)=V(1,s),\qquad A(s)=d\cdot v(s)=2s,\quad
       G(s)=A(s)H(v(s))^2,\qquad D(s)=2v(s)\cdot\omega.
\]
They stand for binary forms of degrees \(2,2\gamma,2\) for \(A,G,D\), respectively. At \(t=0\) in the angular integral use \(y=e^{2i\theta}\). The direction of the spinor \(p(0)\cos\theta+q(0)\sin\theta\) gives a Möbius map from \(y\) to \(s\), since \(p(0),q(0)\) are independent. If \(v_0(\theta)\) is the null vector in the Appendix, \(v_0(\theta)\cdot\omega=1/2\), so
\[
                v_0(\theta)=v(s)/D(s),\qquad
                f(y)=P(v_0(\theta))=G(s)/D(s)^\gamma .               \tag{2}
\]
The two zeros of \(D\) are distinct and correspond to zero and infinity of \(y\), as is also seen by taking the square of the first component of the spinor, equal to \(1/D(s)\) on the finite chart. Differentiating the projective coordinate gives \(ds/d\theta=c_0 D(s)\) with \(c_0\ne0\) fixed for a given frame.

Reality of the coefficients means that the zeros of the binary form \(G\) occur in equal-multiplicity pairs under \(s\mapsto-1/\bar s\), since these parameters describe conjugate projective null vectors. There is no fixed point. Thus each has multiplicity at most \(\gamma\), and equality implies \(G\) is proportional to \(A^\gamma\) because both polar roots occur. Hence \(f\) has poles at both ends in \(y\) except possibly when \(G\propto A^\gamma\) and \(D\) has a polar root. The latter condition is \(d\cdot\omega=\pm1\), by the unit equation.

Work temporarily on a nonconstant analytic arc of the angular curve on which there are two poles. At generic points, the nonzero finite critical values and their critical points can be labeled holomorphically with fixed multiplicities and fixed coincidences of values. One can take a local parameter on the regular locus of the algebraic curve, remove identically repeated factors of the rational derivative over its function field, and avoid zeros of the discriminants and relevant nonidentically zero differences on smaller charts. Only local arcs are needed. For a group with the same critical value choose a common \(\gamma\)-th root of that value and multiply \(D\) by it to obtain a quadratic \(Q_0(s)\). At each critical point choose the branch of \(g=G^{1/\gamma}\) agreeing with \(Q_0\) there. These points are finite nonzero \(s\), since \(A\) has its zeros at zero and infinity and neither can give a finite nonzero value in the two-pole case. If the critical order is \(j\), using order 2 for an ordinary stationary point, then \(g-Q_0\) has order \(j\) there. Differentiating with respect to the parameter of the arc, the quadratic \(\dot Q_0\) vanishes at this point to order at least \(j-1\). It is not identically zero for a regular parametrization, since \(\dot\omega\) cannot be proportional to \(\omega\) for a nonsingular parametrization on the unit quadric. The sum of the \(j-1\) in a group is therefore at most two. This leaves a single simple point, two simple points or a single cubic point.

### A separating contour

The rational function \(f\) with two poles has a positive finite level \(M\) at which the components about the two poles first join as the modulus level is lowered. In detail, every component of \(\{|f|>h\}\) on the projective sphere contains a pole by the maximum principle. At large positive \(h\) there are two components, at small \(h>0\) only one (join the poles by a path missing the zeros). Joinability is monotone in \(h\) and open at each finite value, by compactness of a joining path. At the threshold \(M\) the open superlevel still has two components and their closures intersect. Indeed \(\{|f|\ge M\}\) is connected by nested compact intersections from below and is the closure of the open superlevel by the open mapping theorem. A meeting point must be critical, since at a regular level point the high side is locally connected. Near a critical point at level \(M\), use an analytic coordinate \(u\) with
\[
                           f=f_j \exp(u^j)
\]
by taking a root of a local logarithm; here \(f_j\) is the value at the point. There are \(j=2\) or \(3\) high sectors, labeled by the component they belong to, and \(j\) intervening low sectors.

There is an oriented cycle homologous to the positive circle in \(\mathbb C^*\) lying in \(|f|<M\) except at the meeting points, with exactly one passage through each such point. We explain the construction to fix the local multiplicities. Start with the oriented boundary of the component about zero. Away from the finitely many critical points it consists of regular arcs and circles. There are finitely many by the local models and compactness after removing small coordinate disks about the critical points. Its oriented class is the positive circle: truncate the region about zero by deleting a little disk at zero and cut off the sectors in the small critical disks using the corresponding boundary arcs, then use the boundary of that region. Push the regular level curves slightly into the low side. In each critical disk there are two oriented ends per high sector of the chosen color. Join the ends bounding a low sector between two high sectors of this same color directly in that low sector. If all colors agree this uses all ends, or there were no such ends. If both colors occur there are exactly two color transitions because \(j\le3\). This leaves two ends, one in each of two distinct low sectors. Join them through the critical point along the two central descending rays there. These pairings respect orientation by the boundary orientation of the high sectors. They change no homology class, since the replacements with the same boundary are inside disks away from either pole. The construction permits a finite sum of closed contours; all the angular integral identities apply to that cycle by linearity and its homology. Regular joining arcs may be kept a positive distance below the threshold off any prescribed small neighborhoods of the meeting points.

Choose a meeting value \(f_j\) and rotate \(ik e^{i\gamma\phi} f_j\) to be positive real. On this contour the real maximum for the positive sign occurs exactly at the passages with this value. If these are simple, the straight descending rays give the regular strictly quadratic maximum required by the Appendix. The single simple case is excluded there, and a pair obeys (5) of the Appendix. We next exclude a cubic passage, for which there is only one passage with this value.

### A cubic passage

We supply the needed deformation argument since a splitting cubic need not have uniformly separated ordinary saddles. All integrals here are of the exact angular function, and the analytic relative estimates from the Appendix are used only where the leading real exponent is strictly positive. Outside the neighborhood of the selected point the upper bound (3) of the Appendix gives a strictly smaller exponential rate, also for small fixed perturbations of \(\phi\). For the negative sign use \(\phi+\pi/\gamma\) in place of \(\phi\), leaving the limiting exponent unchanged.

At the central direction write the holomorphic phase, with \(t=1/x\), as
\[
          h_t(\theta)=ik e^{i\gamma\phi} t^\gamma
                           \Psi(v_t(\theta),1/t).
\]
It depends holomorphically on a small Puiseux parameter and has a cubic stationary point at the limit with positive real value. In an analytic coordinate \(w\) depending holomorphically on that parameter it is
\[
                        h_t=C(t)+w^3/3-\nu(t)w,\qquad \nu(0)=0.       \tag{3}
\]
For justification first reduce the initial germ to \(C(0)+w^3/3\) by a local cube root. On a small closed coordinate disk use the Banach algebra of functions continuous there and holomorphic inside. The map taking a scalar constant, a scalar linear parameter, and a varying coordinate function to the right side of (3) has invertible differential at the initial values: the linearization sends \((c,a,b)\) to \(c-aw+w^2 b(w)\). Its inverse is bounded by Cauchy estimates at zero and the maximum principle after division by \(w^2\). The analytic implicit function theorem gives the assertion, shrinking the disk to keep a nonsingular coordinate. By cube-root rotation and choice of orientation arrange the two descent rays to have arguments \(-\pi/3,\pi/3\). At \(t=0\) the logarithmic coordinate construction of the contour gives these straight rays also in the new coordinate near zero, since the value difference there is real negative. At small \(t\) use those same rays in the moving coordinate and connect the outer ends by small arcs in the strict-loss region.

At \(\arg x=\phi\) for the positive sign or \(\arg x=\phi+\pi/\gamma\) for the negative sign, the exponential is \(e^{R^\gamma h_t}\). The local multiplier after taking out \(p_\sigma x^m R^{\gamma/2}\), including the angular differential in the coordinate \(w\), is holomorphic, uniformly bounded and tends locally uniformly to a function nonzero at zero. This follows from (4) of the Appendix, since \(P\ne0\) and \(H\ne0\) there. Use \(\lambda=R^\gamma\) and \(z=\lambda^{2/3}\nu(t)\).

If \(z\) is bounded, on scaling \(u=\lambda^{1/3}w\) the integral after removing \(e^{\lambda C(t)}\), the indicated prefactor and \(\lambda^{-1/3}\), tends to a fixed nonzero factor times
\[
             I(z_*)=\int_{\infty e^{-i\pi/3}}^{\infty e^{i\pi/3}}
                             e^{u^3/3-z_* u}\,du,
                  \qquad z_*=\lim z .
\]
Use the two rays via zero, dominated after scaling by \(C e^{-|u|^3/3+C|u|}\). Existence of the limit follows from the Puiseux expansion on the fixed ray. For the opposite sign the limit is either also zero argument or \(e^{-2\pi i/3}z_*\), since a nonzero limit requires the leading term of \(\nu\) to have power \(2\gamma/3\) in \(t\). Continue the same Puiseux parameter through this change of argument. These two integrals cannot both vanish. Indeed \(I''=z I\) by integration by parts, and \(I(0),I'(0)\) are nonzero by direct integration on the rays (the multipliers of the positive real integrals are \(2i\sin(\pi/3),-2i\sin(2\pi/3)\)). Thus \(I(z)\) and \(I(e^{-2\pi i/3}z)\) solve the same equation with nonzero constant Wronskian. For one sign there is an exponentially growing integral, contradicting the bounded exact right side in (11) of the Appendix.

If \(|z|\to\infty\), perturb \(\arg x=\phi+\delta\) by an arbitrarily small fixed amount for the positive sign. The phase in (3) gains the factor \(e^{i\gamma\delta}\); rotate \(w\) by \(e^{i\gamma\delta/3}\) to restore the cubic normalization. The effective \(\nu\) becomes \(e^{2i\gamma\delta/3}\nu(t)\) with \(t=R^{-1}e^{-i(\phi+\delta)}\). Its limiting argument has nonzero slope in \(\delta\), because the leading power of \(\nu\) is less than \(2\gamma/3\). Choose the perturbation so the effective \(\nu\) avoids the negative real ray by a fixed angle. Retain the same notation after this rotation, with the constant also rotated. Use \(b=\sqrt{\nu}\) of positive real part, so \(\Re b\gtrsim|b|\), \(\lambda |b|^3\to\infty\), \(b\to0\). Use the line \(w=b+i y\) for \(|y|\le r\), with \(r\) fixed small. The polynomial relative to its value at \(b\) there is exactly
\[
                              -b y^2-i y^3/3 .
\]
Here the two ends can be connected to the original outer descent rays keeping the real part below that saddle value by at least \(c|b| r^2\), with \(c>0\) fixed for small \(t\). Explicitly start at \(b\pm i r\) and turn on its circle toward the ray of angle \(\pm\pi/3\). At the start the angle lies inside the corresponding descent sector by at least \(c'|b|/r\); the real cubic is negative with magnitude at least \(c''|b| r^2\) throughout this turn. The linear term is \(O(|b|^2 r)\) and the saddle correction \(O(|b|^3)\). Join by short radial segments on the rays and in a fixed strictly descending sector at their outer ends, allowing for the small rotation. These deformations are in the holomorphic coordinate disk and can be made in the region where the leading real phase is positive. All connecting pieces are negligible since \(\lambda|b|r^2\) grows at least as fast as a fixed multiple of \(\lambda^{2/3}\) eventually. On the line scale \(y=(\lambda |b|)^{-1/2}Y\). The cubic term in the exponential tends to zero on bounded intervals, and the complex Gaussian, with coefficient \(b/|b|\) tending to a point of the open right half-plane, has a nonzero integral by Gaussian domination. The multiplier tends to a nonzero value on this scale. Thus the saddle contributes an exponential of strictly positive leading rate times a nonzero factor on this scale. All parts outside the chart have a fixed exponential loss. This contradicts (11) again, proving exclusion of a cubic passage.

### The paired critical points

On the generic parameter arc considered above we now have, at every angular point, a pair of distinct simple critical points \(s,t\) of the same value satisfying (5) of the Appendix. In the next computation \(t\) denotes a **second projective coordinate**, not the small radius. On a smaller arc choose one pair for which those identities hold identically. This is possible because there are finitely many holomorphic label pairs locally, and a finite union of discrete zero sets cannot cover an open parameter disk. Write \(g_1,g_2\) for the two branches of \(G^{1/\gamma}\) at \(s,t\) chosen above and \(Q_0\) for their common tangent quadratic. The second derivative relation of (5) becomes
\[
          A(s)(g_1''(s)-Q_0'')=A(t)(g_2''(t)-Q_0'').                  \tag{4}
\]
Indeed at either point the projective second derivative of \((g/D)^\gamma\) is \(\gamma (Q_0/D)^{\gamma-1}(g''-Q_0'')/D\). To change to \(\theta\) multiply by \(c_0^2 D^2\), since the first derivative vanishes. Also \(d\cdot v_0=A/D\). The remaining factors are common and nonzero.

The exact integral identity for a quadratic derivative gives
\[
              2(g_2(t)-g_1(s))=(t-s)(g_1'(s)+g_2'(t)).
\]
Since \((g_2'(t)-g_1'(s))/(t-s)=Q_0''\), differentiation along the parameter arc gives
\[
               (g_1''(s)-Q_0'')\,ds+(g_2''(t)-Q_0'')\,dt=0 .
\]
The coefficients are nonzero by simplicity. Using (4) gives \(ds/s+dt/t=0\), hence \(st=C_0\ne0\). Neither point can be constant, since then both would be and the two tangencies would fix \(Q_0\), contrary to variation of \(\omega\). Use \(s\) as parameter after shrinking. Set
\[
                   W(s)=g_1(s)-s^2 g_2(C_0/s)/C_0 .
\]
The quadratic identity just given yields \(W'=2sW/(s^2-C_0)\), so \(W=K(s^2-C_0)\) with a constant \(K\). We show \(K=0\). Otherwise continue the additive identity on paths avoiding the zeros and poles of both radicands. If either branch changes on a based loop, it changes by a constant root of unity. Subtracting the identities forces both changes nontrivial and forces the two summands to be proportional. The original nonzero polynomial difference then makes both single valued, a contradiction. Thus \(G\) is the \(\gamma\)-th power of a polynomial up to a constant: every zero multiplicity is divisible by \(\gamma\) by small loops, with the same true at infinity in the binary form. The two polar zeros then give \(G\propto A^\gamma\). Each branch is proportional to \(s\) in its own argument, so \(W\) is proportional to \(s\) and cannot equal the proposed nonzero quadratic. This proves \(K=0\).

Consequently the quadratic \(Q_0\) is itself invariant under \(Q_0(s)\mapsto s^2 Q_0(C_0/s)/C_0\): the two quadratics have identical values and first derivatives at the two points by the branch identity. In particular \(D\) has this same symmetry. The relation between its constant and quadratic coefficients reads
\[
                    \omega_1+i\omega_2=-C_0(\omega_1-i\omega_2).       \tag{5}
\]
The entire irreducible angular component is in this plane by identity. Raising the relation between the \(g_i\)'s to the power \(\gamma\) shows that the projective roots of \(G\) are preserved with multiplicities by \(s\mapsto C_0/s\).

If \(G\propto A^\gamma\), the equality \(W=0\) requires the two linear branches \(g_i\) to have identical coefficients. A quadratic tangent to this same linear polynomial at two distinct points coincides with it, which is impossible for a simple stationary pair. Thus this case admits no arc with two poles. Otherwise the zero multiset of \(G\) has a nonempty finite set of nonpolar roots. Composing the symmetry \(s\mapsto C_0/s\) with its conjugate by \(s\mapsto-1/\bar s\) gives a dilation with modulus \(|C_0|^2\) or its inverse, preserving that set. Hence \(|C_0|=1\). With \(C_0=-e^{2i\alpha}\) for real \(\alpha\), (5) is the complexification of the real meridian through the horizontal direction \((\cos\alpha,\sin\alpha)\). Reflection in this meridian acts on projective null directions by exactly \(s\mapsto C_0/s\), as is seen from \(v_1+i v_2=-2s^2,\ v_1-i v_2=2,\ v_3=2s\) for \(v=v(s)\).

### Factorization of the first angular equation

When \(G\) is not proportional to \(A^\gamma\) every component has the two-pole property. Each therefore lies in one of the real meridian planes just proved, and equals its intersection with the complex unit quadric since that intersection is an irreducible conic. The linear form of such a plane divides \(f_0\) in the quadric coordinate ring, as the plane ideal there is prime. Divide by these forms repeatedly. When \(G\propto A^\gamma\), necessarily \(H\) is proportional to \((d\cdot v)^m\) on the cone. Each component must lie on one of the two exceptional polar latitudes. Each latitude consists of two complex lines interchanged by real conjugation. Since \(f_0\) is real, presence of either forces both, so the latitude equation divides \(f_0\) in the coordinate ring: its quotient ring is reduced, given by \(\omega_1^2+\omega_2^2=0\) in the two remaining variables. Division by this real form leaves a real quotient.

For completeness the intrinsic polynomial degree on the affine quadric is additive on products because the leading relation is the irreducible quadratic \(Q\): reduce a top term divisible by \(Q\) using \(Q=1\), until the highest class is nonzero modulo \(Q\); those classes multiply in a domain. Hence the only units are constants. Any nonconstant remainder has zeros by the Nullstellensatz and has a curve of zeros by the hypersurface dimension theorem on the smooth affine quadric. Thus the divisions continue to a constant, removing exactly \(m\) linear factors since the top nonzero harmonic of \(f_0\) has degree \(m\). This proves the preliminary alternatives in (1).


### Removing the meridian alternative

Assume (1) of the meridian or polar proof in its meridian case with all its hypotheses, and retain the paired simple critical branches and polar agreement established in its proof and Appendix. Then this alternative is impossible.

Choose coordinates \(d=e_3\) and one of the meridians \(\omega_1=0\). On an open arc \(\omega=(0,b,c)\), \(b^2+c^2=1\), \(bc\ne0\), the two stationary directions are related by reflection across the meridian, as proved by the reciprocal relation \(st=C_0\). Use the open arc with the same two holomorphically labeled saddles at which polar agreement holds, or the infinite set with an interior accumulation of angular points for a fixed pair. In the latter case all meromorphic identities below follow by that accumulation. To select the small-radius germ at each such point use
\[
 \omega(w,b)=(w,b,c(w,b)),\qquad c(w,b)^2=1-b^2-w^2,\qquad c(0,b)=c,
 \quad f(t,\omega)=t^{-m}F(t\omega,t).
\]
The latitude coordinate here is \(c\). Weierstrass preparation gives a Puiseux root \(w(t)\to0\) of \(f(t,\omega(w,b))=0\), keeping \(b\) fixed: the first coefficient has a finite positive order along this transverse disk, even for a repeated meridian. The paired saddles and their phase match can be taken using these very arcs in the contour proof.

On the null cone \(H\) equals a nonzero constant times the product of the horizontal meridian factors, by retaining the highest spherical degree in (1) (a top difference vanishing on the unit quadric is divisible by \(Q\) at highest degree). Use projective vectors \(v_\pm=(\pm X,Y,1)\), \(X^2=-1-Y^2\), at the two directions. They have nonzero last coordinate since \(P\ne0\), and \(X\ne0\) since they are distinct. By reflection symmetry
\[
                g(Y)=P(v_+)=P(v_-)
\]
is a polynomial of degree \(2m\) with nonzero leading coefficient. Indeed the horizontal product squared is unchanged by reflection (the multiset is invariant by (1) and the null-zero reflection law), and no real horizontal factor vanishes at \((\pm i,1)\). The normalized leading phase is
\[
           \frac{g(Y)}{[2(\pm Xw+Y b+c(w,b))]^\gamma}.
\]
At \(w=0\) stationarity implies
\[
                   \frac cb=T(Y)=\gamma\, g(Y)/g'(Y)-Y .
\]
This is nonconstant with \(T(Y)\sim Y/(2m)\) at infinity. The chosen parameters therefore lie on a nonconstant algebraic curve finite over a generic \(Y\), using \(b^2=(1+T^2)^{-1},\ c=b T\) and the equation for \(X\). Pass to an irreducible component containing an accumulating set and use its smooth projective model. It has a point over \(Y=\infty\). At such a point \(b\to0,\ c\to\pm1,\ bY\to 2m c,\ b X\to\pm i\,2m c\).

Continue the full stationary values of the two phases
\[
         t^\gamma\Psi\left(\frac{v_\pm}{2(\pm Xw+Y b+c(w,b))},1/t\right)
\]
by solving the critical equations in the variable \(Y\) at fixed \(w,b,t\), one branch at each of the starting directions. At generic parameters the two Hessians are nonzero. Denote the difference of their stationary values by \(J(w,b,t)\). This is a local analytic function at \(w=t=0\) with algebraic Taylor coefficients meromorphic on the curve (use the implicit recurrence with nonzero Hessian and the rational recursion for the simple large root). In particular no choice of a varying contour is required for the algebraic continuation of each coefficient. The derivative \(J_w(0,b,0)\ne0\) because the two denominator derivatives are \(2X,-2X\), the stationary values are nonzero and the stationarity removes derivatives of \(Y\). The unique analytic root \(w_*(b,t)\) with zero constant term has meromorphic coefficients as well. Equality of polar parts on the chosen Puiseux arc gives \(J(w(t),b,t)=O(t^\gamma)\). Thus \(w(t)-w_*(b,t)=O(t^\gamma)\) by simple division. Consequently the coefficients of degrees less than \(\gamma\) in \(f(t,\omega(w_*(b,t),b))\) vanish identically on this curve, first by the accumulating set and then meromorphic identity. All these steps can start in an open arc of simple labels, with an accumulation point away from the poles of the fixed finite recurrences.

We evaluate this last identity at a point over \(Y=\infty\). Change the local stationary variables to \(y=bY,\ x'=bX\) with \(x'^2=-b^2-y^2\), and \(w=b u\). The normalized null vector is
\[
                  v=\frac{(\pm x',y,b)}{2b(\pm x'u+y+c(bu,b))}.
\]
Write \(\hat v=bv\), holomorphic near the limiting parameters and with \(H(\hat v)\ne0\) there. Its last coordinate vanishes to first order in \(b\), and \(d\cdot v\) stays finite nonzero. The phase multiplied by \(b^{2m}\) is holomorphic at \(b=0\). In detail, to compute \(t^\gamma\Psi\), put \(r=t^{-m}L\) on the outer branch and omit the complement in \(F\) as it affects no polynomial part. The determining equation, after multiplication by \(t^{m\gamma}\), is
\[
             L^\gamma+\sum t^{a_{ph}} L^{p+2h} B_{ph}(v)=0,
             \qquad a_{ph}=m(\gamma-p-2h)-h\ge0 .
\]
Writing \(L=b^{-m}\hat L\) and multiplying by \(b^{m\gamma}\) replaces \(v\) by \(\hat v\) and \(t\) by \(tb\) exactly. The nonzero root at \(tb=0\) is \(-H(\hat v)\) and is simple. The scaled phase is the Taylor truncation through degree \(\gamma\) in \(t\) of \(d\cdot v\,\hat L^2\); this proves holomorphy. At \(b=u=t=0\) the dependence on \(y\) is a nonzero constant times \(y^{2m}/(y+c)^\gamma\). It has a simple stationary point at \(y=2m c\). Both limiting values coincide there and the derivative of their difference in \(u\) is nonzero by the opposite nonzero \(x'\)'s. The two implicit recurrences are therefore regular in these coordinates through \(b=0\). By local uniqueness on the punctured overlap \(w_*(b,t)=b u_*(b,t)\) with \(u_*\) holomorphic near the limiting parameters. All its coefficients in \(w_*\) tend to zero.

It follows that \(f(t,(0,0,\pm1))\) has its coefficients of orders below \(\gamma\) all zero for the limiting sign. But \(f\) has coefficient one at \(t^{m+1}\), since \(p+h\le 2m\) for every lower term. As \(m+1<2m+1\), this is impossible. This concludes the meridian exclusion.


## Appendix. The directional estimates and the ordinary two-point test

# Directional null asymptotics and a two-sign test at the vertex of a wall

### Estimates

Use the following analytic hypotheses. They are written to isolate the asymptotic step from any inverse-problem reduction. Use the bilinear dot product and put \(Q(z)=z\cdot z\),
\[
                      V(a,b)=(a^2-b^2,i(a^2+b^2),2ab).
\]
Let \(m\ge1,\ \gamma=2m+1,\ k>0,\ d\in S^2\). Let the lifted equation on \(r^2=Q(z)\) be
\[
           F(z,r)=r^\gamma+\sum_{p,h}r^p B_{ph}(z)=0,
\]
where \(B_{ph}\) are nonzero homogeneous harmonic polynomials of degrees \(h\), \(p+2h<\gamma,\ p+h\ge m\), \(h\le m\), with \(H=B_{0m}\ne0\). The index \(p\) in this sum is a nonnegative integer; below \(p\in\mathbb C^2\) outside sums denotes a spinor. Put
\[
                  P(v)=(d\cdot v)H(v)^2 .
\]
For \(\sigma=\pm1\) suppose harmonic homogeneous polynomials \(H_\ell^\sigma\) of degrees \(\ell\) satisfy on each compact set
\[
             |H_\ell^\sigma(z)|\le (C/\ell^{1/\gamma})^\ell
                          \quad(\ell\ge1)                              \tag{1}
\]
and for every \(F(z,r)=0,\ Q(z)=r^2\ne0\),
\[
 \sum_{\ell\ge0} Z_\ell^\sigma(kr) H_\ell^\sigma(z/r^2)
             =-p_\sigma r e^{\sigma ikd\cdot z},\qquad |p_\sigma|=1,
 \quad Z_\ell^\sigma(y)= e^{\sigma i y}\sum_{j=0}^{\ell}
       \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-\sigma i y)^j}{j!}.         \tag{2}
\]
Use falling factorials and empty product one. In the application these signs come from an actual scattered wave and reflection of its conjugate, with the incident plane of coefficient one. They require no second illumination.

For \(v=V(p)\), \(H(v)\ne0\), take any local bounded holomorphic null \(u\) with \(2v\cdot u=1\), and let \(r_*(p,x)\) be the large branch of
\[
                 F(xr^2 v+x^{-1}u,r)=0,\qquad
                        r_*=-x^m H(v)(1+O(1/x)).
\]
Define \(\Psi(v,x)\) to be the polynomial part at infinity, including the constant term, of \(d\cdot v\, x r_*^2\). It is independent of the choice of \(u\) and has leading term \(P(v)x^\gamma\). Set \(b_\ell=4^{-\ell}\binom{2\ell}{\ell}\). Define two sums for \(x\ne0\), holomorphic in \(p,x\) there, by
\[
 \begin{split}
 A_\sigma(p,x)&=\sum_{\ell\ge0} H_\ell^\sigma(v)x^\ell,\\
 L_\sigma(p,x)&=\sum_{\ell\ge0} b_\ell^{-1}
                     Z_\ell^\sigma(k/x) H_\ell^\sigma(v)x^\ell.
 \end{split}
\]
For \(R=|x|\to\infty\), locally uniformly in the spinor, these satisfy
\[
 \begin{split}
 \log(1+|A_\sigma|+|L_\sigma|)
            &\le \max(0,\Re(\sigma ikP(v)x^\gamma))+o(R^\gamma),        \tag{3}\\
 A_\sigma(p,x)&\sim p_\sigma x^m H(v)e^{\sigma ik\Psi(v,x)},\\
 L_\sigma(p,x)&\sim
   \sqrt{\pi\gamma\,\sigma ikP(v)x^\gamma}\,
                      p_\sigma x^m H(v)e^{\sigma ik\Psi(v,x)} .          \tag{4}
 \end{split}
\]
The ratios in (4) tend to one uniformly on compacts with \(\Re(\sigma ikP(v)x^\gamma)\ge\epsilon_0 R^\gamma\) for fixed \(\epsilon_0>0\), using the principal root.

Here is a consequence for complex directions at small radius. Let \(\omega(t)=V(p(t))+V(q(t))\), \(Q(\omega)=1\), with bounded convergent Puiseux germs in \(t\) and
\[
                         F(t\omega(t),t)=0 .
\]
Let \(v_t(\theta)=V(p(t)\cos\theta+q(t)\sin\theta)\), with \(\theta\) on the cylinder of period \(\pi\). On a closed piecewise smooth contour (or a finite sum of such contours of total class homologous to the real circle), with total homology class that of the positively oriented real circle, suppose that, for some real \(\phi\), the function
\[
              \Re\{ik e^{i\gamma\phi}P(v_0(\theta))\}
\]
has positive maximum attained at only one or two distinct points. Assume each maximizing point is traversed exactly once in the whole cycle, with precisely one parameter preimage counting parameters modulo their respective periods, in the interior of a smooth regular arc. Assume each is a critical point of the complex polynomial composition \(P(v_0(\theta))\), has nonzero complex second derivative there and lies on a smooth regular contour arc with strictly negative second derivative of that real part in a regular real parameter. Then there must be two. At the two points \(\theta_j\), write \(v_j=v_0(\theta_j)\), \(P''_j=(d/d\theta)^2 P(v_0(\theta_j))\). One has
\[
       P(v_1)=P(v_2),\qquad
              (d\cdot v_1)P''_1=(d\cdot v_2)P''_2.                      \tag{5}
\]
Moreover the two stationary values of \(\Psi(v_t(\theta),1/t)\) continued from these points have identical polar parts in the Puiseux parameter. This is a necessary test. No saddle configuration is assumed to exist in the general inverse problem.

### Proof of estimates

### The large lifted branch

The map \(V\) parametrizes the null cone and \(V(p)\cdot V(q)=-2\det(p,q)^2\). Thus bounded holomorphic complements exist locally at every nonzero \(p\). In the branch equation put \(r=x^m y\) and divide by \(x^{m\gamma}\). The leading equation is \(y^{2m}(y+H(v))=0\). Indeed \(m(p+2h)+h\le m(2m)+m\) in the sum, with equality only at \(p=0,h=m\). The terms from the complement occur with an extra factor \(x^{-2m-2}=x^{-\gamma-1}\) or smaller near the nonzero root. Holomorphic implicit solution in \(1/x\) gives the claimed large branch with locally uniform estimates. Complement changes alter \(y\) by \(O(R^{-\gamma-1})\), proving independence of \(\Psi\). Substituting in the plane also gives
\[
       d\cdot(xr_*^2v+x^{-1}u)=\Psi(v,x)+O(1/R).
\]
The construction applies with \(v\) as variable on the nonzero null cone, so \(\Psi\) is holomorphic in \(v\) there wherever \(H(v)\ne0\).

### A weighted estimate on a segment

Fix a compact set of target spinors with \(H(V(p))\ne0\), and use closed spinor balls of common small radius \(a>0\) about each target \(p_0\), retaining this nonvanishing and uniform constants on slightly larger balls. We omit the sign in sums and write
\[
                  \Phi(p,x)=\sigma ik\Psi(V(p),x),\qquad
             W(p)=R^m\exp\{\max(\Re\Phi(p,x),\epsilon R^\gamma)
                                  +K|p-p_0|^2 R^\gamma\}.             \tag{6}
\]
Here \(0<\epsilon<1\) is arbitrary but fixed. Choose \(K\) large as specified below. The logarithm of \(W\) is Lipschitz on these balls with constant \(O(R^\gamma)\).

From (1), on any such fixed larger compact set, sums with factors \(x^\ell\) cost at most \(e^{C R^\gamma}\) for \(R\ge1\): maximize \(\ell\log(CR/\ell^{1/\gamma})\) and sum the geometric tail beyond a sufficiently large constant times \(R^\gamma\). The same holds with fixed polynomial factors in degree. Truncate at
\[
                    N=\lfloor c R^\gamma\rfloor,\qquad
                    J=\lceil C_1 R^\gamma\rceil
\]
keeping \(N\le\ell\le J\) in a sum denoted by a subscript \(B\). Use small \(c>0\), large \(C_1\). We detail the choices. First take \(0<s_0<1/2\) so small that the global estimate at \(|s_0 x|\) costs at most \(e^{\epsilon R^\gamma/8}\) on the larger compact sets. Then take \(c\) small so \(s_0^{-N}\le e^{\epsilon R^\gamma/8}\) and the absolute sums below \(N\) at radius \(R\) are bounded by \(e^{\epsilon R^\gamma/8}\) for large \(R\), using \(c\log(C/c^{1/\gamma})\to0\). Shrink \(c\) further as needed for the phase comparison below. Choose \(C_1\) so tails beyond \(J\) are bounded by \(e^{-2 R^\gamma}\), uniformly on the enlarged compact sets, and \(c\) with \(c\log(1/s_0)<1/2\). Bounds with a slightly enlarged exponent allow any fixed polynomial factors and \(e^{O(R^m)}\). In particular they permit factors \(Z_\ell^\sigma(kr_*)\) for \(s_0\le s\le1\) on the branch at \(s x\), since the defining sum gives \(|Z_\ell^\sigma(y)|\le e^{2|y|}\). They permit the change of evaluation to \(v+u/((sx)^2 r_*^2)\), using (1) on the corresponding fixed compact set of \(z\)'s. For \(s\le s_0\) the normalized segment bound for the band follows directly from absolute values at \(s_0\), since \(s^{-N}s^\ell\) increases there.

Use the finite norm
\[
      M=\max_{|p-p_0|\le a,\ 0\le s\le1}
                  \frac{|A_B(p,sx)|}{s^N W(p)}
\]
with the removable value at zero. The portion \(s\le s_0\) is \(o(1)\), and the portion \(|p-p_0|\ge a/2\) is \(o(1)\) by taking \(K\) large enough using the global bound. Constants for the following estimates may depend on these fixed choices.

On a band polynomial in \(X\) at a fixed \(p\), use the norm \(\sup_{0<s\le1}s^{-N}|f(sx)|\). A coefficient multiplier \(1/(\ell-h)\) with real \(h<N\) has norm at most \(1/(N-h)\) by integrating \(f(uX)u^{-h-1}\) for \(0<u<1\). For \(|y|\le C R^m\), the multiplier \(Z_\ell^\sigma(y)\) equals
\[
             \sum_{j=0}^{\lfloor N/4\rfloor}
                  \frac{y^{2j}}{2^j j!\prod_{h=1}^j(2\ell-2h+1)}        \tag{7}
\]
up to pointwise errors \(O(e^{-c_2 N\log R})\), with \(c_2>0\). Indeed its equation \(Z''-2\ell Z'/y+Z=0\), obtained from the finite formula or spherical Hankel equation, fixes the Taylor coefficients below degree \(2\ell+1\). Use the exponential bound on \(|y|=N\) for the remainder. The displayed multiplier differs from identity by \(O(R^{2m}/N)=O(R^{-1})\) in segment norm. In what follows, pointwise multiplier errors of this size \(O(e^{-c_2 N\log R})\) before summation are negligible even against the global \(e^{O(R^\gamma)}\) and the factor \(s_0^{-N}\).

For \(|p-p_0|\le a/2\) and \(s\ge s_0\), set \(v=V(p)\), \(r=r_*(p,sx)\), \(u=V(q)\) a bounded complement, and \(y=(s x r)^{-2}=O(R^{-\gamma-1})\). We freeze these parameters in multipliers. For homogeneous harmonic polynomials the exact angular identity is
\[
 [y^j]H_\ell^\sigma(v+yu)=
 \frac{\binom{\ell}j}{\binom{2\ell}{2j}}
                   [t^{2j}]H_\ell^\sigma(V(p+tq)).                    \tag{8}
\]
For proof it suffices to test \((V(w)\cdot z)^\ell\) by the determinant identity. These powers span: the restriction of homogeneous harmonics to the null cone is injective by Fischer decomposition, and the powers of the binary linear forms after restriction span all homogeneous binary forms of degree \(2\ell\) by Vandermonde. For \(1\le j\le N/2\), the prefactor in (8) is the multiplier
\[
          \frac{(2j)!}{4^j j!}\prod_{h=0}^{j-1}\frac1{\ell-h-1/2}
\]
of norm at most \((Cj/N)^j\). On the circle \(|t|=\delta j/R^\gamma\) with a fixed sufficiently small \(\delta>0\), \(W(p+tq)\le e^{Cj} W(p)\) by (6). Cauchy on that circle in (8) gives segment norm, after multiplying by \(y^j\), at most
\[
          M W(p)\left(\frac{C R^{2\gamma}|y|}{Nj}\right)^j .
\]
The sum over positive \(j\le N/2\) costs \(O(R^{-1}) M W(p)\). For \(j>N/2\), Cauchy in the \(y\)-variable itself on a fixed circle using (1) gives a bound \(e^{C R^\gamma}\sum_{j>N/2} (C|y|)^j\) for the summed evaluations in segment norm, since \(s^{\ell-N}\le1\). This is negligible. Applying (7) next to the modified band polynomial and evaluating at \(sx\) gives
\[
 \frac{\left|A_B(p,sx)+p_\sigma r
           \exp\{\sigma ikd\cdot(sx r^2 v+(sx)^{-1}u)\}\right|}
                  {s^N W(p)}
                 \le C R^{-1}M+o(1).                                  \tag{9}
\]
All finite-part and tail errors here decrease exponentially in \(R^\gamma\).

The second term in the numerator divided by \(s^N W(p)\) is uniformly bounded. To see this, if the leading real exponent \(\Re(\sigma ik P(v)x^\gamma)\) is below \(\epsilon R^\gamma/2\), its value at \(sx\) is at most \(\epsilon R^\gamma/2\) and \(O(R^{\gamma-1})\) corrections and \(s_0^{-N}\) fit within the cutoff. Otherwise the derivative of \(\Re\Phi(p,sx)\) in \(s\in[s_0,1]\) is at least \(c_3 R^\gamma\) for fixed \(c_3>0\), using the leading power. Take \(c\) so small that \(N/s_0<c_3R^\gamma\); division by \(s^N\) still leaves the maximum at 1. This proves the bound. By (9) and the outer portions of the supremum, \(M\le C\) for large \(R\). Now use \(p=p_0,s=1\), so the spatial penalty is zero. This proves (3) for \(A\) on the nonvanishing charts, with an arbitrarily small cutoff, and proves (4) there for \(A\) on strictly positive sectors by choosing \(\epsilon<\epsilon_0/2\). In fact its relative error is \(O(R^{-1})\).

### Circle weights and the upper bound near zeros

To pass to \(L_\sigma\), use the exact multiplier
\[
      b_\ell^{-1}=(\ell+1/2)\int_0^1 u^\ell(1-u)^{-1/2}\,du.           \tag{10}
\]
First discard \(Z_\ell^\sigma(k/x)\) from the band, temporarily. Thus the band sum with multiplier (10) is the integral of
\((X\partial_X+1/2)A_B(p_0,X)\) at \(X=u x\) against \((1-u)^{-1/2}du\). Its norm on the segment \(X=s x\), with the normalization \(s^{-N}\), is bounded by \(C R^\gamma W(p_0)/\sqrt N\). Indeed the weighted band estimate just proved applies also with base point \(x'\) satisfying \(|x'/x-1|\le R^{-\gamma}\), with the **same** band limits. All the choices of small and large cutoffs can be made with strict margins, so the estimates are uniform for this relative change of radius. The weights at the target differ by at most a fixed factor by the polynomial derivative bound. Thus on the circle \(X=s u x'\) the sum is bounded by \(C(su)^N W(p_0)\); Cauchy differentiation in \(X\) costs \(C R^\gamma\) for the Euler derivative, and \(\int_0^1 u^N(1-u)^{-1/2}du=O(N^{-1/2})\). Reinsert \(Z_\ell^\sigma(k/x)\) with (7), using its distance \(O(R^{-2}/N)\) to identity in norm and the negligible Taylor error. This proves the upper estimate for \(L\) on these charts. Low degrees and the high tail also cost negligibly by (1), since \(b_\ell^{-1}=O(\sqrt{1+\ell})\).

On the positive sectors the leading term of (10) can be found more precisely. Use \(p=p_0\) and \(\phi_0=\sigma ik P(v)x^\gamma\). The integrated part with \(u\le1-\eta\), for any fixed small \(\eta>0\), is negligible by the \(u^N\) bound, with cutoff chosen below \(\epsilon_0/2\). For \(u\ge1-\eta\) the estimate (4) for \(A\) applies at \(X=u x\) with a slightly smaller positive constant. Differentiating the relative asymptotic by Cauchy on a relative circle of radius \(R^{-\gamma}\), with the exponential varying by at most a constant factor and the omitted bands still negligible, gives
\[
 (X\partial_X+1/2)A_B(p,X)
   =(1+O(R^{-1}))\,\gamma u^\gamma \phi_0\,
                    p_\sigma (ux)^m H(v)e^{\Phi(p,ux)} .
\]
After factoring off \(e^{\Phi(p,x)}\), the exponent has real part bounded above by \(-c_4(1-u)R^\gamma\) for a fixed \(c_4>0\). With \(s=R^\gamma(1-u)\) the exponent difference is \(-s\gamma\phi_0/R^\gamma+o(1)\) uniformly for bounded \(s\). The dominating kernel is \(s^{-1/2}e^{-c_4 s}\). Its complex Laplace counterpart has integral \(\sqrt\pi(\gamma\phi_0/R^\gamma)^{-1/2}\) on the positive half-line, with principal root. This yields exactly the factor \(\sqrt{\pi\gamma\phi_0}\) in (4) with uniform relative error tending to zero. The reinstatement of \(Z_\ell^\sigma(k/x)\) above is negligible at this scale.

For \(H(V(p))=0\) the upper estimate with an arbitrarily small positive cutoff follows by the maximum principle in a complex line of spinors. At each such point choose a line on which the polynomial is not identically zero, and a small circle around the point avoiding its zeros and with \(|kP(V(p))|\) arbitrarily small. The same holds in a compact thin family of parallel translated circles. The upper bounds already proved on that family imply the same bound near the point. A finite cover of a compact spinor set using these neighborhoods and the nonvanishing charts proves (3). Normal convergence throughout the domains of the sums follows from (1).

### Exact angular mean and stationary values

For any homogeneous harmonic \(H_\ell^\sigma\) one has
\[
     \frac1\pi\int_0^\pi H_\ell^\sigma(V(p\cos\theta+q\sin\theta))\,d\theta
                       = b_\ell H_\ell^\sigma(V(p)+V(q)).
\]
For a power of a null form this is the elementary moment of \((A\cos\theta+B\sin\theta)^{2\ell}\), by the determinant identity; use the same spanning argument as in (8). By holomorphy and periodicity any indicated contour can be used. Put \(x=1/t\). Applying (2) at \(r=t\), \(z=t\omega(t)\), yields
\[
 \frac1\pi\int L_\sigma(p(t)\cos\theta+q(t)\sin\theta,x)\,d\theta
                         =-p_\sigma t e^{\sigma ik t d\cdot\omega(t)}. \tag{11}
\]
The right side is \(O(|t|)\) in modulus.

For \(\sigma=+1\), first use \(\arg x=\phi\). Near the indicated maxima (4) holds with a uniform sector constant. Away from small neighborhoods of the maxima (3) gives a strict exponential loss relative to the maximal leading real exponent, since that exponent is strictly positive. The stationary points of
\[
               x^{-\gamma}\Psi(v_t(\theta),x),\qquad x=1/t,
\]
continue as convergent Puiseux series \(\theta_j(t)\) by the implicit function theorem at the nondegenerate critical points. In taking these series fix an arbitrary local determination of the Puiseux parameter, continuing it when changing the argument of \(t\). The limiting polynomial composition and the limiting contour are the same on all determinations. Write \(\Psi_j(t)=\Psi(v_t(\theta_j(t)),1/t)\).

We detail the local asymptotic in (11). Move each small contour segment to the translated segment through its continued saddle, joining endpoints by small arcs in the strict-loss region. The exponent is holomorphic near the segment and the amplitude before approximation is holomorphic as well. For a regular real parametrization with tangent \(\tau_j\) at the limiting point, the real part of the exponent relative to the continued value is bounded by \(-c R^\gamma s^2\) in a fixed small interval of the centered real parameter \(s\). This follows by Taylor expansion and the strict negative second derivative, also after a small change of \(\arg x\). On scaling \(s=R^{-\gamma/2}y\), the exponential quotient tends on bounded intervals to the Gaussian with exponent \(\sigma ik e^{i\gamma\arg x}P''_j\tau_j^2 y^2/2\); here the argument is fixed. The rest is dominated by a fixed Gaussian times a bounded factor after removing the common powers of \(R,x\). Formula (4) is uniform on this segment; hence its relative error contributes \(o(1)\) on that scale. Consequently the contribution, including the factor \(1/\pi\), is
\[
      (D_{j,\sigma}+o(1))\,p_\sigma x^m e^{\sigma ik\Psi_j(t)},
\qquad
 D_{j,\sigma}
   =\frac{\tau_j H(v_j)}{\pi}\,
       \frac{\sqrt{\pi\gamma\,\sigma ik e^{i\gamma\arg x}P(v_j)}
                          \sqrt{2\pi}}
            {\sqrt{-\sigma ik e^{i\gamma\arg x}P''_j\tau_j^2}}.        \tag{12}
\]
Both square roots of complex numbers use the right half-plane determination. The coefficient is nonzero and its square is
\[
                          -2\gamma H(v_j)^2 P(v_j)/P''_j.            \tag{13}
\]

A single maximum is impossible by (11). If two complex values of \(P\) differ at the two maxima, rotate the argument of \(x\) slightly to make one real maximum strictly dominant. Both leading critical points stay stationary, the curvature inequalities persist and the rest of the contour stays strictly lower by compactness away from their neighborhoods. This is again impossible. When the two leading values agree, any nonzero polar term in \(\Psi_1-\Psi_2\) would also produce exponential dominance, by choosing the nearby fixed ray so the highest polar coefficient after multiplication by \(ik\) has nonzero real part there. A power \(t^{-a}\), \(a>0\) rational, permits such a choice on every open interval of angles. This proves equality of polar parts.

Let \(B\) be the constant term of \(\Psi_1-\Psi_2\) on this cover. To use \(\sigma=-1\) change \(\arg x\) to \(\phi+\pi/\gamma\). The leading real parts, curvature inequalities and constants in (12) are then identical to those for \(\sigma=+1,\arg x=\phi\), since \(\sigma e^{i\gamma\arg x}\) is unchanged. Both constant terms of the Puiseux expansions are unchanged by continuation, and the polar equality persists. Formula (11), divided by either diverging stationary contribution, implies for both signs
\[
                          D_{1,+} e^{\sigma ik B}+D_{2,+}=0 .
\]
Thus \(D_{1,+}^2=D_{2,+}^2\). By (13), \(P(v_1)=P(v_2)\ne0\), and \(P(v_j)=(d\cdot v_j)H(v_j)^2\), this is precisely (5). This proves the test.

