# Excluding polar vertices by the first angular perturbation

## Statement

Assume the analytic hypotheses (1) and (2) of the directional estimates in the Appendix, with \(m\ge2\), the polynomial \(F\) real and all its terms as specified there. The polar alternative
\[
 f_0(\omega)=C (d\cdot\omega-1)^{J_+}(d\cdot\omega+1)^{J_-},
 \quad J_++J_-=m,\qquad C\ne0                                      \tag{1}
\]
on the unit quadric is impossible. Here \(f_0\) is the constant term in \(t\) of \(f(t,\omega)=t^{-m}F(t\omega,t)\). Thus the analytic hypotheses cannot hold in this polar case. The result uses the two signs of a fixed plane. No claim is made here about general walls with no such polynomial or point continuation.

## Proof

Take \(d=e_3\); write \(z=\omega_3\), \(\eta=(\omega_1,\omega_2)\), \(\eta\cdot\eta=1-z^2\). All angular polynomials are restricted to the complex unit quadric. The hypotheses give
\[
                f(t,\omega)=\sum_{j=0}^{m} t^j f_j(\omega)+t^{m+1},
        \qquad \deg f_j\le m-j ,
\]
because \(p+h=m+j,\ p+2h\le2m\) for each term contributing to \(f_j\). For each \(j\) there is at most one term in any harmonic degree, so \(f_j=0\) identically means that all those \(B_{ph}\) vanish. The top harmonics give \(H(v)=C(d\cdot v)^m\) on the null cone, by taking leading forms modulo \(Q\). In this proof we use the estimates (3), (4) and exact angular integral (11) of the Appendix.

### Small arcs at a pole

Write \(j_0\ge1\) for the first nonzero index after the constant term, counting the monic term as \(f_{m+1}=1\). Uniformly for \(H(v)\ne0\) on compact sets,
\[
   t^\gamma\Psi(v,1/t)=P(v)+O(t^{j_0}),\qquad
                P(v)=C^2(d\cdot v)^\gamma,\quad \gamma=2m+1.          \tag{2}
\]
Indeed put \(r=t^{-m}L\) in the large-root computation in the Appendix and ignore the complement to compute the polynomial part. The exponent for a lower term \(B_{ph}\) in the normalized equation is \(a=m(\gamma-p-2h)-h\). With \(j=p+h-m\), one has
\[
                    a-j=(m+1)(2m-p-2h)\ge0 .
\]
Thus for \(j=0\) the nonleading terms have exponent at least \(m+1\); the nonzero leading root is \(-H(v)\), simple. In particular if \(j_0=1\), the coefficient of \(t\) in (2) is exactly \(2(d\cdot v)H(v) B_{2,m-1}(v)\), interpreting a missing term as zero. This follows by dividing the equation at leading order by \(L^{2m}\), since the term with \(a=1\) must have \(p+2h=2m\).

Let \(\varepsilon=\pm1\) with \(J=J_\varepsilon>0\) and take the local branch \(z=\varepsilon\sqrt{1-\eta\cdot\eta}\). In the angular mean at \(\omega=(\eta,z)\) choose an analytic frame so that
\[
    v_\eta(\theta)|_{\eta=0}=(i e(\theta),\varepsilon)/2,
      \qquad d\cdot v_\eta(\theta)
           =\frac{\varepsilon}{2}(1-i\eta\cdot e(\theta))+O(|\eta|^2).
                                                                         \tag{3}
\]
Here \(e(\theta)\) runs around the horizontal unit circle once as \(\theta\) runs through a period \(\pi\). The notation \(v_\eta\) denotes the null vector in the integral, unrelated to a unit tangent on the real wall. To check the choice, at the pole decompose \(\omega\) as the sum of \((\pm i e_1,\varepsilon)/2\) and lift each by \(V\). The cross term in \(V(p\cos\theta+q\sin\theta)\) is perpendicular to both and has the required imaginary length by nullity. Changing a spinor sign chooses the orientation. Transport an orthonormal frame by an analytic complex orthogonal transformation taking the pole to \(\omega\), for instance by orthogonalization, and lift the two transformed null vectors continuously by local roots. This gives the same transported angular parametrization by the cross-term identity. The derivative of its vertical coordinate follows directly from \(2v_\eta\cdot\omega=1\) and \(z=\varepsilon+O(|\eta|^2)\). We use \(y=e^{2i\theta}\) with an orientation for which \(e=( (y+y^{-1})/2,(y-y^{-1})/(2i))\). All expansions hold on compact subsets of \(0<|y|<\infty\).

There cannot be a Puiseux solution of \(f=0\) at this pole with
\[
        \eta(t)=t^\alpha u+o(t^\alpha),\qquad
                  0<\alpha<j_0,\quad u\cdot u\ne0.                     \tag{4}
\]
Indeed the limiting phase in (2) is the nonzero real constant \(P_0=C^2(\varepsilon/2)^\gamma\). Its first variation is \(t^\alpha(-i\gamma P_0 u\cdot e(\theta))\). The Laurent polynomial in parentheses is \(a y+b/y\) with \(ab\ne0\). On the circle \(|y|=\sqrt{|b/a|}\) it is a nonzero complex constant times a real cosine. Select a fixed ray \(x=1/t=R e^{i\phi}\) and the positive sign such that \(\Re(ik e^{i\gamma\phi}P_0)>0\) and the real part of the rotating coefficient of the cosine after multiplication by \(ik e^{i(\gamma-\alpha)\phi}\) is nonzero. This is possible on every open interval of admissible angles, choosing a continuous Puiseux determination. After removing the common exponential \(\exp(ik P_0 x^\gamma)\), the integral has a single ordinary stationary maximum at scale \(R^{\gamma-\alpha}\). For precision, the normalized nonconstant phase
\[
       t^{-\alpha}\big(t^\gamma\Psi(v_\eta,1/t)-P_0\big)
\]
is holomorphic in a Puiseux parameter near the fixed circle and converges with derivatives to the indicated cosine. The maximum continues by the implicit function theorem. Move its short contour segment to the nearby saddle, keeping endpoints joined in the strict-loss region. The strict negative real second derivative persists; scale the real parameter by \(R^{-(\gamma-\alpha)/2}\) to get the nonzero Gaussian contribution as in (12) of the Appendix. After extracting \(p_\sigma x^m R^{\gamma/2}\), the multiplier in (4) of the Appendix tends to a nonzero **constant** over the circle and the nearby deformations, by (3) above. The full leading real exponent stays uniformly positive so the relative estimate applies on all these pieces. Outside the maximum chart one loses a fixed positive multiple of \(R^{\gamma-\alpha}\) in the real exponent, after extracting the common factor. This contradicts the \(O(|t|)\) right side of (11) in the Appendix.

At the pole the order of \(f_j\), for each \(1\le j\le m+1\), must consequently satisfy
\[
              \operatorname{ord}_{\eta=0} f_j\ \ge\
                             2J-j/j_0.                                \tag{5}
\]
Indeed restrict to \(\eta=s u\) on a generic line with \(u\cdot u\ne0\), preserving the orders of all nonzero coefficients. The equation has order \(2J\) in \(s\) at \(t=0\), hence by preparation a unit times the product of \(2J\) factors \(s-s_i(t)\), with convergent Puiseux roots. Each root has order at least \(j_0\) by (4), allowing identically zero roots. The coefficient of \(s^i\), \(i<2J\), therefore has order in \(t\) at least \(j_0(2J-i)\), also after multiplication by the unit. This proves (5). For \(J=0\) the inequality holds without an argument.

In particular \(f_{j_0}\) has orders at least \(2J_\varepsilon-1\) at the two poles. If \(j_0=m+1\) this is impossible at either pole of positive multiplicity. For the other indices, a polynomial \(f_j\) of degree at most \(m-j\) decomposes on the quadric into terms
\[
         (\omega_1\pm i\omega_2)^h p_h^\pm(z),
                   \qquad \deg p_h^\pm\le m-j-h,\qquad h\ge0,
\]
using \((\omega_1+i\omega_2)(\omega_1-i\omega_2)=1-z^2\) and counting \(h=0\) once. Distinct azimuths cannot cancel the lowest Taylor order at a pole by rotation of the horizontal coordinates. For any nonzero term at \(j=j_0\) the sum of the two orders is
\[
       2h+2\operatorname{ord}_{1}p_h^\pm
                   +2\operatorname{ord}_{-1}p_h^\pm\le 2(m-j_0).
\]
Its lower bound is \(2m-2\), even if one pole has multiplicity zero (in that case the true bound is stricter). Therefore \(j_0=1\), both multiplicities are positive, and equality is necessary. Each \(h\) occurring in \(f_1\) is odd and the polynomials \(p_h^\pm\) are constants times
\[
             (z-1)^{J_+-(h+1)/2}(z+1)^{J_--(h+1)/2}.                  \tag{6}
\]
Only nonnegative powers occur, and the constants for opposite azimuths are conjugate by reality.

### The first simultaneous perturbation

At either pole set \(\eta=t u\). By (5),
\[
                    Q_\varepsilon(u)=
            \left.t^{-2J} f(t,(tu,\varepsilon\sqrt{1-t^2u\cdot u}))
                                               \right|_{t=0}
\]
is a polynomial of degree \(2J\) in the two complex coordinates, with leading part a nonzero constant times \((u\cdot u)^J\). Every zero \(u\) of this polynomial is reached by a bounded Puiseux arc \(u(t)\to u\) giving an actual lifted zero for \(t\ne0\). Restrict the displayed holomorphic divided equation to a transverse disk on which \(Q_\varepsilon\) has an isolated zero there, and use preparation. Along any such arc
\[
           t^\gamma\Psi(v_{\eta(t)}(\theta),1/t)
                          =P_0+t\, L_u(y)+o(t),                       \tag{7}
\]
where the error is holomorphic in a Puiseux parameter after division by \(t\), and
\[
       \frac{L_u(y)}{P_0}=-i\gamma u\cdot e(\theta)
                +2 B_{2,m-1}(v_0(\theta))/H(v_0(\theta)).             \tag{8}
\]
In (8) \(v_0\) is the polar vector of (3). The last quotient is a Laurent polynomial with exactly the azimuths of \(f_1\). In fact \(B_{2,m-1}\) on the null cone is the homogeneous part of degree \(m-1\) obtained from (6) with the transverse factors, since subtracting traces does not change cone values. At \(v_0\) those factors give nonzero constants times \(y^{\pm h}\) and the vertical coordinate is nonzero.

We prove that no \(h\ge3\) can occur. Otherwise let \(h\) be the largest one. For all \(u\), \(L_u\) has poles at both ends of the cylinder of order \(h\), and has the form
\[
                       L_u(y)=a y+b/y+L_0^*(y),                     \tag{9}
\]
where \(a,b\) are invertible affine coordinates on the \(u\)-plane and \(L_0^*\) is fixed. Consider any irreducible component of \(Q_\varepsilon=0\) in these coordinates. We show it must be a line of finite nonzero slope, incompatible with the highest homogeneous part, proportional in these coordinates to \((ab)^J\).

### The critical values of (9)

On an open regular arc of the component label all critical points, orders and coincidences of critical values holomorphically, omitting exceptional parameter values. This is possible since we are factoring polynomial equations over an algebraic curve, using squarefree parts and local analytic branches. For each group with the same critical value \(c\), differentiate \(L_u-c\) with respect to a regular parameter of the component. At a critical point of order \(j\) the derivative has a zero of order at least \(j-1\). After multiplication by \(y\) this derivative is
\[
                        \dot a y^2-\dot c y+\dot b .
\]
It is nonzero as a polynomial because the parameter is regular. Thus each group contains only one ordinary stationary point, a pair of such points, or one cubic point. Orders are orders of vanishing of \(L_u-c\). Only critical points in \(\mathbb C^*\) are counted here.

There is a cycle homologous to the positive unit circle on which \(|L_u|\le M\) for some \(M>0\), with equality at one or more critical points. Each equality point is visited exactly once, via two distinct central descent rays in the local coordinate \(\log(L_u/c)=v^j\). Here is the construction. Lower the modulus threshold from infinity until the two superlevel components about zero and infinity first join. All components of the open superlevel have poles by the maximum principle, and for small positive levels a path between the poles misses the finitely many zeros. Thus the joining threshold \(M\) is positive and finite. At \(M\) the open superlevel still has two components by openness of joinability. Their closures meet since the closed superlevel is connected by nested intersection of connected compact superlevels from below and is the closure of the open one. Any such meeting is critical by the regular level theorem. Use the oriented boundary of the high component about zero, truncating the point zero and the sectors in small critical disks if necessary; its class about zero is one. Away from critical points push the finitely many regular level arcs slightly toward lower modulus. At a critical point the high sectors alternate with low sectors in the displayed logarithmic coordinate. Color a high sector by its high component. Join adjacent ends of the boundary of the zero component directly in the low sector between two high sectors of its own color. At a meeting of both colors there are exactly two transitions since \(j\le3\), hence two remaining ends, entering distinct low sectors. Join those once through the stationary point by the central descending rays there. At a nonmeeting all ends have already been joined. These replacements respect the boundary orientation and preserve homology since the disks contain no pole. The level graph off the small disks has finitely many arcs and circles by compactness and regularity. The resulting finite sum of contours has the stated properties, in particular single traversal of every maximum.

Pick a meeting value \(c\). Let \(N=2m=\gamma-1\). Choose \(\phi\) so that \(ik e^{iN\phi}c\) is positive real. Consider the following rays of \(x=R e^{i\phi_l}\) and signs:
\[
                 \phi_l=\phi+l\pi/N,\qquad \sigma_l=(-1)^l .
\]
Then \(\sigma_l e^{iN\phi_l}=e^{iN\phi}\), and
\(\sigma_l e^{i\gamma\phi_l}=e^{i\gamma\phi} e^{il\pi/N}\).
There are two consecutive \(l\)'s with \(\Re(\sigma_l ik e^{i\gamma\phi_l} P_0)>0\), since every open semicircle contains at least \(N-1\ge3\) consecutive grid points. For each of them (4) of the Appendix applies uniformly on the entire fixed contour and small deformations. After extracting
\[
         p_{\sigma_l} x^m R^{\gamma/2}
                         \exp(\sigma_l ik x^\gamma P_0),
\]
the remaining integrand, with angular differential \(d\theta=dy/(2iy)\), is
\[
                         D_l(t,y)\exp(R^N h_t(y)),
       \qquad h_t(y)=ik e^{iN\phi}
              \frac{t^\gamma\Psi(v_{\eta(t)}(\theta),1/t)-P_0}{t}.
\]
Here the subscript on \(D_l\) indexes the ray. This holomorphic multiplier tends uniformly on compact contour neighborhoods to a nonzero constant depending on the ray, independent of \(y\), by (3) and (4) of the Appendix and the constancy of \(H(v_0)\) and \(P_0\). The phase family \(h_t\) is holomorphic in a chosen Puiseux parameter at zero by (7), and has limit \(ik e^{iN\phi}L_u(y)\). Use the same Puiseux continuation for the two rays. The exact angular identity (11) of the Appendix requires this normalized integral to be exponentially small of order at most \(e^{-c' R^\gamma}\) for some \(c'>0\), since the original right side is \(O(|t|)\).

For ordinary stationary passages, the local Gaussian estimate is particularly simple. The stationary point moves holomorphically in the Puiseux parameter, so translate a small contour segment with it, joining in the strict-loss region. The strict quadratic maximum gives Gaussian domination on scale \(R^{-N/2}\), as in the proof of (12) of the Appendix. It contributes
\[
    (D_l^* K_j+o(1)) R^{-N/2}
                 \exp(R^N h_t(y_j(t))),\qquad
    K_j=\frac{\tau_j\sqrt{2\pi}}
                  {\sqrt{-ik e^{iN\phi} (L_u)''_{\theta,j}\tau_j^2}} ,   \tag{10}
\]
where \(D_l^*\ne0\) is common to the passages on the ray (including any normalization of the mean), \(\tau_j\) is the oriented tangent in \(\theta\) coordinates and the root is principal. The rest loses a fixed fraction in the real exponent at scale \(R^N\). Thus one simple passage with value \(c\) is impossible. For two simple passages the polar parts of the two stationary values of
\[
                    \Psi(v_{\eta(t)}(\theta),1/t)-P_0 t^{-\gamma}
\]
must agree. Otherwise perturb the ray by a small fixed angle to make the first differing polar term have nonzero real part after including the sign and \(ik\). This keeps positivity of the leading real constant and the strict quadratic maxima of the first modulation at the two passages. One exponentially dominates the other, which is impossible. The difference of the two constant terms is independent of continuation of the Puiseux parameter. The two consecutive rays therefore require \(K_1 e^{\sigma_l ik B}+K_2=0\) for both signs, where \(B\) is that constant difference. The tangents and the phases in (10) are identical on the two rays. Hence \(K_1^2=K_2^2\), giving
\[
                             (L_u)''_{\theta,1}=(L_u)''_{\theta,2}.   \tag{11}
\]

For clarity we exclude the cubic case in detail. At a cubic passage reduce \(h_t\) locally to
\[
                         C(t)+w^3/3-\nu(t)w,\qquad \nu(0)=0
\]
in an analytic coordinate depending holomorphically on the Puiseux parameter. First use the local cube root at zero parameter. On a small closed disk in this coordinate use the Banach space of continuous functions holomorphic inside, with sup norm. The map from the constant, the linear parameter and the coordinate function to this cubic expression has derivative \((c,a,b)\mapsto c-aw+w^2b(w)\) at the starting data. This is invertible with bounded inverse by Cauchy estimates and division after subtracting the first two Taylor coefficients. The analytic implicit function theorem and a smaller disk give the claim. Choose the cube-root rotation and orientation so the two descending rays are \(-\pi/3,\pi/3\), and in the moving coordinate use those rays with short outer connectors in the strict-loss region. The multiplier including the coordinate derivative is bounded on the chart with nonzero limiting value at zero.

Put \(\lambda=R^N,\ z_*=\lambda^{2/3}\nu(t)\). If bounded, \(z_*\) converges on each fixed ray. After scaling \(w=\lambda^{-1/3}v\) and extracting \(e^{\lambda C(t)}\lambda^{-1/3}\), the integral tends to a nonzero multiple of
\[
                 I(\lim z_*)=\int_{\infty e^{-i\pi/3}}^{\infty e^{i\pi/3}}
                                      e^{v^3/3-(\lim z_*)v}\,dv.
\]
Domination on the two rays through zero is by \(e^{-|v|^3/3+C|v|}\) times a constant. The two limits of \(z_*\) are related by the factor \(e^{-2\pi i/3}\), because a nonzero finite limit requires leading Puiseux power \(2N/3\) and the change in \(\arg t\) is \(-\pi/N\). But \(I(z)\) and \(I(e^{-2\pi i/3}z)\) have no common zero: integration by parts gives the equation \(I''=z I\) for both functions, and their constant Wronskian is nonzero by direct integration of \(I(0)\) and \(I'(0)\) on the two rays. Those integrals are positive real moments times \(2i\sin(\pi/3)\) and \(-2i\sin(2\pi/3)\), respectively. This contradicts the required smallness on at least one ray.

If \(|z_*|\to\infty\), perturb the selected argument by a small fixed angle \(\delta\). Rotate the cubic coordinate by \(e^{iN\delta/3}\), so the effective linear parameter is \(e^{2iN\delta/3}\nu(t)\) with the new \(t\). Its limiting argument changes with nonzero slope since the initial power is less than \(2N/3\). Avoid the negative real ray by a fixed angle. For the principal square root \(b_*\) of the effective parameter one has \(\Re b_*\gtrsim |b_*|,\ b_*\to0,\ \lambda |b_*|^3\to\infty\). Use the line \(w=b_*+i s,\ |s|\le r\) for fixed small \(r>0\), in the rotated coordinate. Relative to the stationary value the exact phase is \(-b_*s^2-is^3/3\). At both ends turn along the circle of the endpoint radius to the corresponding descending ray: the starting angle is inside that descent sector by at least \(c|b_*|/r\). The negative real cubic along the turn has magnitude at least \(c' |b_*|r^2\), the linear term is \(O(|b_*|^2r)\) and the stationary correction \(O(|b_*|^3)\). The outer ends can thus be rejoined within strict loss, including the small ray rotation. Connectors are negligible since \(\lambda |b_*| r^2\) grows faster than \(\lambda^{2/3}\) up to a fixed constant. Scaling the line by \(s=(\lambda |b_*|)^{-1/2}Y\) yields Gaussian domination and a nonzero complex Gaussian integral, since \(b_*/|b_*|\) tends to a point in the open right half-plane and the cubic tends to zero on bounded intervals. This gives a nonzero contribution with strictly positive limiting real exponent at scale \(\lambda\), again impossible.

We have proved (11) for some identically tied pair on a parameter subarc. Indeed there are only finitely many possible labeled pairs, and their critical equalities and (11) are holomorphic conditions. A finite union of discrete sets cannot cover an arc. Restrict to such a pair \(y_1,y_2\). Differentiate the equality of critical values:
\[
                    \dot a(y_1-y_2)+\dot b(1/y_1-1/y_2)=0 .
\]
Thus both derivatives are nonzero and \(y_1 y_2=\dot b/\dot a\). Differentiating stationarity in the logarithmic variable gives
\[
     \big((y\partial_y)^2 L_u\big)(y_j)\,\frac{\dot y_j}{y_j}
                         +\dot a y_j-\dot b/y_j=0 .
\]
The leading coefficients here are equal and nonzero by (11) since \(\partial_\theta=2i y\partial_y\). Adding the two equations yields \((y_1y_2)'=0\). Thus \(\dot b/\dot a\) is a nonzero constant, and the component is a line of finite nonzero slope. This is impossible since the highest homogeneous part of \(Q_\varepsilon\) in \(a,b\) is proportional to \((ab)^J\). This contradiction disposes of every \(h\ge3\) in (6).

### The linear shift

Only \(h=1\) remains. There is a nonzero real horizontal vector \(A\) with
\[
            f_1=C(A\cdot\eta)(z-1)^{J_+-1}(z+1)^{J_--1}.
\]
On the null cone \(B_{2,m-1}(v)=C(A\cdot v_\perp)(d\cdot v)^{m-2}\). Thus (8) becomes
\[
                  L_u(y)/P_0=-i(\gamma u-4A)\cdot e(\theta).
\]
If \((u-4A/\gamma)\cdot(u-4A/\gamma)\ne0\) this is a nondegenerate cosine on an appropriate circle. Exactly the single ordinary maximum argument for (4), now with \(\alpha=1\), gives a contradiction for each such zero of \(Q_\varepsilon\). Hence every zero is on the two isotropic lines centred at \(4A/\gamma\). Factorization over \(\mathbb C\) and the top part of \(Q_\varepsilon\) imply it is a nonzero constant times
\[
                    ((u-4A/\gamma)\cdot(u-4A/\gamma))^J .
\]
Indeed any irreducible factor must define one of those lines, and each multiplicity is \(J\) by the top term.

The term of degree \(2J-1\) of \(Q_\varepsilon\) can come only from \(f_1\). Relative to the top term, the ratio is \(-A\cdot u/(u\cdot u)\), by the exact identity \(f_1/f_0=(A\cdot\eta)/(z^2-1)\) at \(\eta=t u\). The translated power instead has ratio \(-8J A\cdot u/(\gamma\,u\cdot u)\). Since \(A\ne0\), this requires \(\gamma=8J\), impossible for the odd integer \(2m+1\). This concludes the proof.

## Appendix. Directional estimates and the exact angular integral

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

