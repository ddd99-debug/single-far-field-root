# Nonlinear isolation and the exclusion of arbitrarily small tilts at a resonant double wall

## Statement

Use the three-dimensional sound-soft problem and the full complex outgoing coefficient in the convention \(s(r\theta)=e^{ikr} F(\theta)/(4\pi r)+O(r^{-2})\). Work first at \(k=1\). Put
\[
 T_0=(-15+\sqrt{160\pi^2-375})/4,\quad
 a=-\pi+\sqrt{\pi^2+T_0},\quad b=a+2\pi,\quad q=a/b.
\]
Write \(P(x)=(5x^3-3x)/2,\ x=\omega_3\) on the unit sphere, \(H_l=j_l+i y_l\) for the outgoing spherical Hankel function, and
\[
 \zeta=u+i v,\qquad .08\le u\le .09,\quad v=.1,\qquad
 I_*=-i H_0(a)j_0(r)-i\zeta H_3(a)j_3(r)P(x).
\]
Here \(I_*\) is an auxiliary entire illumination. A pair matches for an entire Helmholtz illumination if its two full complex scattered far fields agree for that same illumination. The two concentric spheres of radii \(a,b\) match for \(I_*\).

There are neighborhoods of this pair of complete walls in the smooth radial graph topology and of \(I_*\) in the topology of smooth convergence of entire Helmholtz solutions on real compact sets with the following properties.

1. For **each** nearby illumination there is at most one matching ordered pair in the wall neighborhood. The inverse on the set of matches is locally Lipschitz in the following sense. For each integer \(l\ge0\), after shrinking neighborhoods, the difference of the two radial functions of any two such matches in \(C^l\) is bounded by \(C_l\) times a fixed finite real compact \(C^{L_l}\) norm of the difference of their illuminations.
2. Consider any nearby **axially symmetric** entire illumination \(I\) and
\[
                        I+\tau e^{i d\cdot X}
\]
with \(0<|\tau|\) sufficiently small, complex \(\tau\), and \(d\) any real unit vector. A matching pair in the neighborhood requires \(d=\pm e_3\), and both complete walls are axially symmetric. There is no initial symmetry hypothesis on either deformation. There is no lower bound on the tilt of a nonaxial direction, no relative size restriction on the wall motions and \(\tau\), and no path or finite order of onset assumption. The axial illumination can vary independently at every stage.

By dilation and rotation use \(kX\) in rotated coordinates for any prescribed \(k>0\) and any chosen axis. The nonzero atom can be normalized to coefficient one by dividing the entire illumination by \(\tau\). The axial term persists. This result concerns a route to the original connected-body question through exact matches, and does not settle that question.

## Proof

The proof uses the two radial modes behind C095, the angular contact idea of Propositions 273 and 332, and the high azimuth test of 69-AR1. We give the needed arguments. In particular a loss in a shape estimate is allowed, and we will keep control when the incident perturbation has almost no higher azimuthal content.

### The radial data

Let \(E_l=H_l(b)/H_l(a)\) and denote by \(E\) the spherical multiplier. For \(l=0,3\) set
\[
 \phi_l(r)=y_l(a)j_l(r)-j_l(a)y_l(r).
\]
Then \(U_*=\phi_0+\zeta \phi_3 P\) differs from \(I_*\) by an outgoing field, and vanishes at both radii. Indeed \(E_0=q\), and using
\(r^4 j_3=(15-6r^2)\sin r+(r^3-15r)\cos r\) and the corresponding \(y_3\) with \((\sin,\cos)\) replaced by \((-\cos,\sin)\), proportionality of the two coefficient vectors follows from \(2T_0^2+15T_0+75-20\pi^2=0\). Thus
\[
 E_3=q^4(15-6b^2)/(15-6a^2)<0.
\]
The Wronskian gives the two radial derivatives
\[
 Q_a=\gamma(1+\zeta P),\quad Q_b=\alpha+\beta\zeta P,\qquad
 \gamma=-a^{-2},\quad\alpha=-1/(ab),\quad\beta=-1/(b^2 E_3).
\]
In particular \(\rho=\alpha/\beta=E_3/q\) lies in \((-.027,0)\), and \(0<q<.101,\ .7<a<.71,\ b<7\). The real-sphere pressures never vanish. On the complex direction quadric \(Q_b,Q_b^\#\) have no common zero, where the sharp conjugates polynomial coefficients.

### A boundary equation on the inner wall alone

Use the inner parametrization \(X(y)=R(y)y,\ y\in S^2\), with normal \(n\) into the fluid. All walls here are strictly convex by proximity. For each unit tangent \(w\) at \(y\) let \(w'\) be its rotation by the short rotation taking \(y\) to \(n\). Write \(Y=(U^+,U^-)\) for the physical total and its conjugate on real points, continued with their respective radiation signs. The incident pair is \(I_{\rm tot},I_{\rm tot}^\#\), with complex conjugation of the argument before conjugation of the value. Consider
\[
       Z=X(y)+s n+\lambda(n+i w'),\qquad 0\le s\le b-a+\delta
                                                               \tag{1}
\]
for small fixed \(\delta>0\). The reference common root is
\(\lambda_s=(b^2-(a+s)^2)/(2(a+s))\). Its vector derivative is
\[
 R_*=(a+s)(Q_b(\Xi),Q_b^\#(\Xi))/b,\qquad
 \Xi=((a+s)y+\lambda_s(y+iw))/b .
\]
It is bounded away from zero in vector norm.

We detail regularity and the choice of continuation. Entire real-space Helmholtz solutions are holomorphic on each required complex compact with estimates by a real compact norm. For example, use the interior Green formula on a sphere of sufficiently large radius. The squared distances there have positive real part on the given bounded complex set and on a ball containing it. For the scattered part use the single layer on the inner wall with its true Dirichlet trace, using the positive roots on the real exterior. The inner Dirichlet spectrum starts above 1 by containment in a ball of radius less than \(\pi\). The trace single layer \(S^\pm\) is invertible, with principal symbol \(1/(2|\xi|_\Gamma)\) in the induced metric. Indeed its local kernel starts with the tangent-plane Newton kernel, and the polar expansion gives a classical elliptic operator of order \(-1\). Its kernel is zero by exterior and interior uniqueness and the normal jump, and the adjoint has the same property. Inverses vary smoothly as operators between consecutive Sobolev spaces near this wall, by the inverse formula, and as order-one pseudodifferential operators by the parametrix and that formula for the smoothing remainder. This argument also applies to exterior fields with prescribed boundary data.

For \(t=X(y)-X(z)\) the square of the source distance in (1), divided by \(2\lambda\), is
\[
      s+n\cdot t+i w'\cdot t+
             (|t|^2+2s n\cdot t+s^2)/(2\lambda).
                                                               \tag{2}
\]
Near \(s=0\) take \(\lambda\) near the positive reference value. The real part is bounded below by a positive constant times \(s+|t|^2\). Use the product of the two positive-side square roots. For \(s>0\) the same choice continues along the reference path until near \(b-a\), where there is uniform clearance even at \(\lambda=0\). These choices agree with the real exterior by the straight real \(\lambda\)-paths starting at zero for \(s>0\), with small negative \(\lambda\) allowed at the far end. They give holomorphy in the interior parameters and smooth limits up to \(s=0\), including derivatives in the Cartesian target on smooth data.

For clarity, near the only singularity in (2) take source coordinates relative to the foot, with one coordinate \(w'\cdot t\) and the other the transverse tangent projection. The derivative of (2) in the first coordinate is \(i+O(|t|)\) for real \(s\) small. Extra inverse powers caused by differentiating the kernel can be transferred to the smooth density by integration by parts in that coordinate. In detail write the kernel as an analytic function of the squared distance plus its inverse square root times another analytic function. For a term \(D^{-j-1/2}\), \(D\) the expression in (2), \(j\ge1\), use \(\partial_1(D^{-j+1/2})/((-j+1/2)\partial_1D)\) with compact cutoffs. The last inverse square root is dominated by \(C/|t|\). This proves continuity for every fixed finite list of derivatives, including shape derivatives, with estimates by finitely many smooth seminorms, uniformly on a sufficiently small neighborhood for that list. The argument starts at \(s>0\). It justifies passage to the contact limit also for the differentiated identities below.

Define \(\lambda\) in (1) by the simple scalar equation \(R_*^*Y=0\) near \(\lambda_s\), using Hermitian transpose. The scalar derivative at the reference is \(|R_*|^2\), so the choice is smooth and uniform over the compact frame and \(s\) set. At **any exact match** sufficiently near, the full \(Y\) vanishes at this root, and all its Cartesian differential columns there are proportional to \(Y_\lambda\).

Here is the propagation argument. Rellich and the outer hard condition put a real zero surface of the inner total near the far end of (1), meeting the normal at some \(s\) close to \(b-a\). This is an analytic zero surface germ by a regular real quadrature and the implicit function theorem. Both components vanish on its complexification. The ruling derivative is nonzero as a vector there. Continue this common graph along (1) for decreasing \(s>0\). Locally fix a constant row nonzero on \(Y_\lambda\), and use the simple scalar graph for that row. The other component vanishes identically on the graph wherever the common germ has arrived, by holomorphic identity in a small connected parameter box. One can use Cartesian complex translations of the ruling with a complementary complex two-plane as parameters. At any limiting interior value use the same simple-graph box about the limit, which contains arriving germs, so that the common graph persists. In each such box the common root is also the selected scalar root by local uniqueness. This proves propagation by openness and closedness, including the differential assertion. Pass to \(s=0\) by the smooth limits and nonvanishing of \(Y_\lambda\).

At \(s=0\) form the residual
\[
       {\cal R}(R,I_{\rm tot})(y)
       =\fint_{w\perp y}\frac{\det(Y_\lambda,Y)}{2i}\,dw
                                                               \tag{3}
\]
at the selected roots, using columns in the order displayed and averaging over the unit circle. It is real by reflected frames and vanishes at matches. It is smooth, with each finite derivative estimate needing only finitely many derivatives of the data, by (2) and the scalar root formula. At an exact match its derivative is
\[
         {\cal T} h + {\cal L} J
         =\fint\frac{\det(Y_\lambda,\dot Y)}{2i}\,dw ,             \tag{4}
\]
where \(h=\dot R,\ J=\dot I_{\rm tot}\). The field variation in (4) is at fixed Cartesian target. Motion of the evaluation point drops out by proportionality. For \({\cal T}\) the variation is the outgoing and incoming pair with wall trace
\[
                  -(y\cdot n)h\,\partial_n Y .
\]
Indeed the Eulerian derivative has that trace by differentiating the zero Dirichlet condition, solves Helmholtz, and has unchanged radiation signs and zero incident term. This can also be seen by differentiating the single layers at fixed exterior targets, using a moving collar for the real boundary trace. More explicitly, pull back the real problem by a collar diffeomorphism equal to identity outside a fixed ball. The transformed elliptic Dirichlet problem with the exact sphere radiation map is invertible by the ordinary exterior theory. Differentiation of the inverse gives smooth material derivatives up to the wall, and subtracting transport gives the stated Eulerian derivative. Continue first to open-side targets and then pass to (2). For \({\cal L}\) the field variation is the total at the fixed inner wall with illumination \(J\) and its reflection. Both operators are taken at the actual data. Their formulas on the right of (4), using the indicated trace and incident problems, make sense smoothly also near a match without imposing the matching condition.

### Uniform estimates with loss of derivatives

We give details because uniform bounded inversion on the exponential angular scales fails. Use the classical scalar pseudodifferential calculus on the sphere, with the \(e^{iy\cdot\xi}\) convention, in particular the composition, adjoint, elliptic parametrix and Sobolev mapping theorems (see e.g. [Melrose, Chapter 6](https://math.mit.edu/~rbm/iml/Chapter6.pdf)). We use real linear formulas extended complex linearly in the scalar wall input. The operator \({\cal T}\) has order \(-1/2\) and depends smoothly on the data in this calculus.

Indeed, for the shape term use \(S^{\pm,-1}\) on the indicated trace and average the resulting layer evaluation with the smooth weights from (4). In local coordinates on the fixed sphere, let the parameter difference be \(y-z=\epsilon\theta\), \(|\theta|=1\). In (2) at \(s=0\) the expression divided by \(\epsilon\) is
\[
                 i w'\cdot X'(y)\theta+O(\epsilon)
\]
with real part at least \(c\epsilon\). As a function of the integration angle of \(w\), the leading term has two simple zeros. After averaging, the singular kernel has the form \(\epsilon^{-1/2}\) times a smooth function of \(y,\theta,\epsilon\) up to \(\epsilon=0\), plus a smooth kernel. In fact, to differentiate near each zero use the same integration by parts as for (2), now in the angle. The final inverse half-power is uniformly integrable there since the imaginary part has derivative bounded away from zero. The analytic part of the kernel is smooth before averaging. All assertions hold with derivatives in the smooth input data. The expansion in \(\epsilon\) gives order \(-3/2\) before applying the inverse trace. To recall the symbol estimate, localize a Taylor remainder of degree of vanishing \(M\) to \(\epsilon\asymp 2^{-j}\). Each frequency derivative of order \(p\) after Fourier transform gives a bound \(C_L 2^{-j(3/2+M+p)}(1+2^{-j}|\xi|)^{-L}\) by rescaling and integration by parts. This also works for base derivatives. The homogeneous terms give the principal and successive symbols by Fourier transformation away from zero. This proves the claimed smooth operator estimates, including with any fixed number of parameter derivatives.

At the reference shape the leading term in the averaged kernel for each component uses
\[
     \big(0+i w\cdot(y-z)\big)^{-1/2}
       =\pi^{-1/2}\lim_{\eta\downarrow0}
          \int_0^\infty e^{-t\eta-itw\cdot(y-z)}t^{-1/2}\,dt
\]
in orthonormal coordinates, up to a common positive constant. Thus the principal symbol selects \(w=-\xi^\#/|\xi|\), with a common positive factor times \(|\xi|^{-3/2}\), by polar coordinates in frequency. Here \(\xi^\#\) is the metric dual. The trace inverses have the same positive leading multiplier proportional to \(|\xi|\). In (4) the two real pressure polynomials combine by a determinant. Consequently the principal symbol of \({\cal T}_*\), up to a real nonzero constant, is
\[
  |\xi|^{-1/2}\{P(c x-i s_1 z)-\rho P(x)\},\qquad
 c=(q^{-1}+q)/2,\quad s_1=(q^{-1}-q)/2,\quad
 x=y_3,\quad z=\langle \xi^\#/|\xi|,\nabla x\rangle .              \tag{5}
\]
For example the determinant factor before the common multipliers is \(q\gamma v(\alpha P(x)-\beta P(\Xi_3))\). The sign of the imaginary shift in (5) matters.

Write the operator as \(A+i B\) with self-adjoint \(A,B\) and real principal symbols \(a_0,b_0\). At every zero of (5),
\[
          \partial_\xi a_0\,\partial_y b_0
                      -\partial_y a_0\,\partial_\xi b_0>0 .         \tag{6}
\]
Indeed \(P(t)=\rho P(x)\) has three simple real roots for real \(|x|\le1\), one in \((-.1,.1)\) and the others in \(\pm(.7,.9)\), by the endpoint values and monotonicity there. Thus \(z=0\), \(|x|<.2\), and \(|P'(c x)|>1\). At this zero the expression up to a strictly positive factor is
\[
        (cP'(cx)-\rho P'(x))s_1 P'(cx)|\nabla x|^2>0.
\]
Here \(c>4.9,\ |P'(x)|\le6\). This proves (6), which persists uniformly at characteristic points for nearby data by compactness on the cosphere.

For all integers \(j\ge1\), near the reference,
\[
 \|h\|_{H^{j-1}}
       \le C_j(\|{\cal T} h\|_{H^j}+\|h\|_{H^{j-3/2}}).             \tag{7}
\]
To see this first at order zero, \(i[A,B]\) is self-adjoint of order \(-2\) with principal symbol the left side of (6). Adding \(C(A D A+B D B)\), where \(D\) has principal symbol \(|\xi|^{-1}\), makes the symbol uniformly strictly positive on the cosphere for large fixed \(C\). Choose \(D\) self-adjoint with \(C\|D\|_{L^2\to L^2}<1\) by removing finitely many smooth modes on both sides of a compact operator. The resulting operator is bounded above in quadratic forms by \({\cal T}^*{\cal T}\). It bounds \(c_0\|h\|_{H^{-1}}^2-C_0\|h\|_{H^{-3/2}}^2\) from below, by factoring the positive symbol as a square of order \(-1\), using the elliptic parametrix and bounding the order \(-3\) remainder. Constants can be uniform by the smooth dependence just proved. Apply this estimate to an elliptic order-\(j\) operator on \(h\). The commutator has order \(j-3/2\), giving (7).

Once \({\cal T}_*\) is shown injective on \(L^2\), (7) gives
\[
               \|h\|_{H^{j-1}}\le C_j \|{\cal T} h\|_{H^j}.         \tag{8}
\]
Indeed a violating sequence for data tending to the reference, normalized on the left, converges along a subsequence weakly there and strongly in \(H^{j-3/2}\). The limit is in the kernel by distributional passage to the limit. Then (7) contradicts normalization. For each finite list of orders it suffices to take a sufficiently small neighborhood.

### The kernel on the whole sphere

At the reference an illumination variation \(J\) has regular mismatch \(g=J|_b-E(J|_a)\), where the subscripts denote the two radii. The shape variation at \(b\) is \(-E(Q_a h)\). Thus (4) vanishes exactly when
\[
                  \Im\{\overline{Q_b}(g-E(Q_a h))\}=0
                     \quad\text{on the real sphere}.               \tag{9}
\]
In fact (4) is \(-q\) times the angular average of the holomorphic version of this imaginary part evaluated at \(c y+i s_1 w\). On degree \(l\) averaging acts by \(P_l(c)>0\), with \(P_l\) the Legendre polynomial. This follows by the zonal averaging formula continued polynomially, with positivity for \(c>1\) from the roots or the integral representation. For finite spherical inputs this calculation uses the ordinary separated solutions at complex radius \(b\), on the determination from the exterior. For the shape input pass by density in \(L^2\), using the continuity of (4) and testing each fixed coefficient. For incident plane waves and their derivatives one may also approximate by regular finite spherical sums on larger real balls with all fixed derivatives.

Separate cosine and sine azimuths of absolute order \(m\), including only the constant for \(m=0\). Use the basis
\[
  c_{lm}(1-x^2)^{m/2} P_l^{(m)}(x),\qquad
  c_{mm}=1,\quad c_{l+1,m}/c_{lm}=2(l-m+1)/(2l+1),
\]
times that azimuthal function. Superscript \((m)\) means ordinary derivative. In this basis multiplication by \(x\) sends column \(l\) to \(l+1\) with coefficient \(1/2\) and \(l-1\) with coefficient
\[
                   b_l=2(l^2-m^2)/(4l^2-1)
\]
by the Legendre recurrence, with \(b_m=0\). At each fixed \(m\) the basis norms stay bounded above and below by positive constants depending on \(m\), since the squared norm ratio of consecutive vectors is \(2 b_{l+1}=1+O_m(l^{-2})\). Hence the coefficients of an \(L^2\) input are bounded. No uniform equivalence across \(m\) is assumed.

Write \(M\) for multiplication by \(P\), \(E_l=R_l+i J_l\) (here \(J_l\) is a real multiplier). After division by \(\gamma\beta\), the shape side of (9) has matrix
\[
 C_{ij}=\{v(\rho R_i-R_j)+u(\rho J_i+J_j)\}M_{ij}
       +(u^2+v^2)(M\,{\rm diag}(J_l)\,M)_{ij}
       +\rho J_i\,{\bf1}_{i=j}.                                     \tag{10}
\]
The incident side is
\(\gamma^{-1}[\rho\Im g+ M(u\Im g-v\Re g)]\).
Crucially, \(M_{l+3,l}=5/16\) for **every** \(l,m\), and the four possible entries per row at offsets \(\pm1,\pm3\) all have modulus at most 1. Indeed \(0\le b_l\le2/3\), the raising-by-one coefficient is \(5(b_l+b_{l+1}+b_{l+2})/8-3/4\), and the two lowering coefficients are as in the code below.

Use rows \(i=n+3\) for \(n\ge m\). For \(n\ge24\) the diagonal term \(-vR_n(5/16)\) dominates the sum of the absolute values of **all** remaining contributions by a factor greater than two. Here are details of the infinite estimate. The radial identities give
\[
 |rH_l(r)|^2=\sum_{j=0}^l\frac{\binom{2j}{j}}{4^j}
                  \frac{(l+j)!}{(l-j)!}r^{-2j}.
\]
For example, the finite Hankel recurrence gives a polynomial in \(r^{-2}\) with constant one. For the product of the two solutions of \(f''+p f=0,\ p=1-l(l+1)/r^2\), use \(G'''+4pG'+2p'G=0\) to obtain the displayed coefficients. Relative to the leading \(j=l\) term the sum is between \(1\) and \(\exp(2r^2/l)\), since the downward ratio at \(j\) is at most \(2r^2/[l(l-j+1)]\). Hence
\[
 e^{-a^2/l}\le |E_l|/q^{l+1}\le e^{b^2/l}.
\]
By the regular Bessel power series, for \(r=a,b\)
\[
 |j_l(r)/H_l(r)|\le
 \frac{\exp(49/(4l+6))\,7^{2l+1}}
      {(2l+1)!!(2l-1)!!}\qquad(l\ge24).
\]
Indeed the regular series starts with \(r^l/(2l+1)!!\), and successive absolute ratios are \(r^2/[2j(2l+2j+1)]\) at step \(j\). The bound is decreasing and below \(10^{-18}\) at 24. Thus \(|J_l|\le10^{-16}|E_l|\), and \(|E_{n+j}|/|E_n|\le9q^j\) for \(j\ge0,\ n\ge24\). In units \(v|E_n|\), the remaining real-transfer terms are bounded by
\[
                  9(q^2+q^4+q^6+4|\rho|q^3)<.095 .
\]
All terms with \(J_l\) together cost less than \(10^{-10}\), using at most 16 entries in the two multiplications and intermediate indices at least \(n\). This proves the dominance, also when backward columns are present.

For \(m<24\) the finite verification in the appendix treats \(m\le n<24\), **including** their couplings to all higher columns. Divide each row by \(w_n=(5/16)v\max(|R_n|,|J_n|)\). For this rectangular row block \(B\), with \(p=24-m\) rows and \(p+9\) columns starting at \(m\), the code constructs a real square matrix \(X_m\) such that
\[
             \|X_m B-[{\rm Id}_p\ \ 0]\|_{\infty\to\infty}<.265
                       \quad(.08\le u\le.09).                     \tag{11}
\]
There are no further columns since (10) has bandwidth at most six. A bounded kernel sequence is therefore zero, by taking its supremum and using the two strict bounds. This proves the required injectivity and (8). We will also use the tail dominance directly with nonzero right sides for \(m\ge24\).

### Isolation of the pair

For a matching configuration and another match with radial and illumination differences \(h,\Delta I\) (here \(h\) is the inner difference), Taylor expansion of (3) at the first and (8) at \(j=1\) yield
\[
       \|h\|_{L^2}\le C(\|\Delta I\|_{C^L(K)}+\|h\|_{C^L}^2)
\]
for some finite \(L\) and real closed ball \(K\). All second derivative bounds used here follow from (2) and the trace inverses on a fixed smooth neighborhood, with higher input seminorms if needed. For instance the straight interpolation stays in the domain of the simple scalar root. Sobolev interpolation bounds the square by \(C\|h\|_{L^2}\|h\|_{H^{2L+6}}\), and the latter high norm is small. Increase \(j\) in (8) and \(L,K\) in the Taylor estimate for the corresponding bound in each \(C^l\), using the same interpolation with the already controlled \(L^2\) norm. This proves the asserted bounds on the inner wall. On the outer wall solve the single real radial equation obtained by projecting the inner physical total against the reference pressure, i.e. taking \(\Re(\overline{Q_b} U)\). Its radial derivative at the reference is \(|Q_b|^2>0\). The inner layer solution on this separated real collar depends smoothly on the input and inner radius, giving the outer bounds and uniqueness. In particular when the incident field is axial a sufficiently small match is axial by rotating the pair. One may use rotation-invariant neighborhoods about the axis.

### Keeping every small azimuthal signal

Suppose there are oblique matches tending to the reference, with \(I\to I_*\), \(\epsilon=|\tau|\to0\) and inner radius \(R\to a\) smoothly. Use sequences and suppress their indices. Rotate about the axis so \(d=(\sigma,0,t)\) with \(\sigma>0,\ \sigma^2+t^2=1\). Pass to \(t\to t_0\in[-1,1]\) and \(\tau/\epsilon\to\eta,\ |\eta|=1\). The azimuth derivative \(h=\partial_\varphi R\) has mean zero in that angle and satisfies exactly
\[
               {\cal T}h+{\cal L}J=0,\qquad
                   J=\tau\partial_\varphi e^{i d\cdot X}.          \tag{12}
\]
This follows by rotating both walls and the illumination together. With the rotation action given by changing the argument on functions, the frame construction, (3), \({\cal T}\) and \({\cal L}\) are equivariant about this axis, using simultaneous conjugation on operators.

Let \(P_{\ge r}\) retain absolute azimuths at least \(r\). We claim, for each fixed positive integer \(r\), in every fixed smooth norm,
\[
                     P_{\ge r} h=O(\epsilon\sigma^r).              \tag{13}
\]
All norms on the incident side use fixed real compact balls, allowed to enlarge as needed. For the plane and its angular derivative the corresponding estimates with factor \(\epsilon\) after multiplication by \(\tau\) follow by Taylor expansion in the transverse term \(i\sigma X_1\) about zero, keeping \(t\) fixed. For \(r=1\) use (12) and (8) at arbitrarily high fixed orders. The same high-mode bounds on \(h\) transfer to \(R\) by taking the periodic primitive of mean zero.

Here is the induction in detail. An operator has angular component of index \(j\) if it sends input modes \(l\) to modes \(l+j\), equivalently it transforms by the character \(j\) under conjugation. Use complexifications of real linear maps for this accounting, treating a complex incident field as two real components. Projection onto a bounded set of indices uses the circle Fourier integral. The complementary projection is bounded as identity minus this finite projection in the relevant operator norms with rotation-invariant space norms.

Assume (13) through \(r=M\). Then for \(1\le r\le M\) the operator parts of \({\cal T},{\cal L}\) at absolute indices at least \(r\) are \(O(\epsilon\sigma^r)\), with any given finite output regularity and sufficiently high input regularity. To see this expand the smooth operator formulas of (4) at the axial average of the data in the nonaxial input, through degree \(r-1\). The remainder is \(O((\epsilon\sigma)^r)\) by the finite derivative bounds. A term containing a factor of absolute index at least \(r\) has the required bound by hypothesis. In the remaining finite sums, indices add by equivariance of each derivative at axial data, and their absolute values must sum to at least \(r\) for a contribution to survive. This proves the operator assertion. This uses only the **inner** radial graph and the illumination since the outer wall does not occur in (4).

For \({\cal L}J\) at absolute indices at least \(M+1\), the input tail already costs \(O(\epsilon\sigma^{M+1})\), while an input at \(1\le|l|\le M\) requires operator index at least \(M+1-|l|\) in modulus. Those terms are \(O(\epsilon^2\sigma^{M+1})\). The same argument bounds the high output of \({\cal T}P_{<M+1}h\) by \(O(\epsilon^2\sigma^{M+1})\). The low output of \({\cal T}P_{\ge M+1}h\) requires a nonzero operator index and is thus \(O(\epsilon\sigma)\,O(\epsilon\sigma^M)\) by induction. Consequently the **whole** output on \(P_{\ge M+1}h\) is \(O(\epsilon\sigma^{M+1})\), proving (13) by (8).

For each fixed \(m\ge1\) pass in (12) to the sine azimuth \(m\) after dividing by \(-m\epsilon\sigma^m\). The inner unknowns are precompact in every fixed smooth norm by (13) and a diagonal extraction. Contributions of other indices disappear. Indeed the indices below \(m\) have the extra factor \(\epsilon\) just proved, and from all absolute indices at least \(m\) an operator part of nonzero index also gives this extra factor. The axial operator parts converge to the reference operators, which preserve the sine and cosine separately. Thus (9) must be solvable in **each** sector \(m\) for the following forcing, with the same \(t_0,\eta\). It is the limit of the cosine coefficients of the plane times \((\tau/\epsilon)/\sigma^m\), transferred to the mismatch \(g\). There is no restriction that the limiting wall velocities for different \(m\) form a joint smooth field.

### Incompatibility at high absolute azimuth

In our basis the forcing at \(l=m+s\), \(s\ge0\), is
\[
 g_l=2(2l+1)\eta i^l (j_l(b)-E_l j_l(a))
               \frac{s!}{(2m+s)!}\frac{P_l^{(m)}(t_0)}{c_{lm}} .
                                                               \tag{14}
\]
This follows by expanding the plane as \(\sum(2l+1)i^l j_l(r)P_l(d\cdot y)\) and applying the real Legendre addition formula. The azimuthal factor \(\sigma^m\) has already been divided out. This computation holds also in the limit \(t_0=\pm1\).

Put \(I_m=2(2m+1)j_m(b)(2m-1)!!/(2m)!\), positive for large \(m\). Then
\[
 \frac{g_m}{I_m}=\eta i^m(1+o(1)),\qquad
 \sup_{s\ge0}q^{-s}|g_{m+s}|/I_m\le C.                             \tag{15}
\]
In detail, \(|P_{m+s}^{(m)}(t_0)|\le(2m-1)!!\binom{2m+s}{s}\). Differentiate the Legendre generating function \(m\) times and majorize the two binomial factors at \(t_0=\cos\theta\) by taking both \(e^{\pm i\theta}\) equal to one. The regular radial series above gives \(j_l(r)=r^l(1+O(1/l))/(2l+1)!!\) for the two fixed radii. Hence \(E_l j_l(a)/j_l(b)=O(q^{2l+1})\). The ratio of regular radial terms from \(m\) to \(m+s\) is bounded by \(C b^s/\prod_{i=1}^s(2m+2i+1)\). After including \(1/c_{m+s,m}\), this gives the bound \(C(1+s)(b/2)^s/s!\) before multiplying by \(q^{-s}\).

For each large \(m\) any solution recovered above has a bounded sequence of coefficients \(h_l\). The tail dominance now covers **all** shifted rows, with diagonal size bounded below by \(c_2 |E_m|q^{n-m}\). By (15) and the finite bandwidth, their right sides are bounded by \(C I_m q^{n-m}\). Thus
\[
                       \sup_{l\ge m}|h_l|\le C I_m/|E_m|
\]
with constant independent of \(m\). In the unused row \(i=m\), the one-\(M\) terms have coefficients \(M_{m,m+1},M_{m,m+3}=O(1/m)\) or smaller by the explicit \(b_l\). The imaginary radial multipliers divided by \(|E_m|\) tend to zero at all fixed offsets. Consequently the left side in this row is \(o(I_m)\). The right side is
\[
               \gamma^{-1} I_m\{\rho\,\Im(\eta i^m)+o(1)\}.
\]
The imaginary part has absolute value at least \(1/\sqrt2\) along one residue class modulo four. Since \(\rho\ne0\), this is impossible.

This excludes any sequence of oblique matches with the stated convergences, giving the neighborhoods in the second assertion by metrizability. The mechanism depends on the complete two-wall contact equation and on the particular atom through (14). Exact mixed axial returns are consistent with the conclusion.

### Appendix. Finite rational certificate for (11)

Here is the complete Python 3 computation. The pair of endpoints in class I is scaled by \(S\). All operations enclosing the test use integer outward rounding. The float inverse only proposes a rational multiplier, whose success is checked without relying on its accuracy. The arctangent series uses 160 terms, with next term less than \(1/S\), and the tangent addition identity gives Machin's formula. The two real sequences in seq are the real and imaginary parts of \(H_l(x)/H_0(x)\) by the three-term recurrence. The exponential in \(H_0(b)/H_0(a)\) is one. The three entries returned by B are the coefficients in powers of \(u-.085\), including the row divisor. The code tests the sum of the three absolute row sums weighted by \(1,1/200,1/40000\), padded by all nine possible extra columns. It prints True.

```python
from math import isqrt

S=10**200
class I:
    def __init__(self,a,b=None):
        self.a=a
        self.b=a if b is None else b
    def __neg__(x): return I(-x.b,-x.a)
    def __add__(x,y):
        y=iv(y)
        return I(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __sub__(x,y): return x+(-y)
    def __rsub__(x,y): return -x+y
    def __mul__(x,y):
        y=iv(y)
        if x.a==x.b==0 or y.a==y.b==0: return I(0)
        t=[a*b for a in (x.a,x.b) for b in (y.a,y.b)]
        return I(min(t)//S,-((-max(t))//S))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=iv(y)
        assert y.a*y.b>0
        return x*I(S*S//y.b,-((-S*S)//y.a))
    def __rtruediv__(x,y): return iv(y)/x
    def mag(x): return max(abs(x.a),abs(x.b))
    def mid(x): return (x.a+x.b)/(2*S)
def iv(x):
    if isinstance(x,I):return x
    assert isinstance(x,int)
    return I(x*S)
def sq(x):return x*x
def rt(x):return I(isqrt(S*x.a),isqrt(S*x.b)+1)
def atan0(n):
    a=sum(iv((-1)**r)/((2*r+1)*n**(2*r+1)) for r in range(160))
    return a+I(-1,1)
pi=16*atan0(5)-4*atan0(239)
T=(-15+rt(160*sq(pi)-375))/4
a=rt(sq(pi)+T)-pi
b=a+2*pi
q=a/b
N=24
def seq(x):
    f,g=[iv(1),1/x],[iv(0),iv(-1)]
    for l in range(1,N+10):
        for z in (f,g): z.append((2*l+1)*z[l]/x-z[l-1])
    return f,g
c,d=seq(a)
e,f=seq(b)
R,J=[],[]
for i in range(N+10):
    z=q/(sq(c[i])+sq(d[i]))
    R.append(z*(e[i]*c[i]+f[i]*d[i]))
    J.append(z*(f[i]*c[i]-e[i]*d[i]))
r=R[3]/q
assert 0<q.a and q.b*1000<101*S and r.b<0 and r.mag()*1000<27*S
v=iv(1)/10
u=iv(17)/200
def inverse(A):
    n=len(A)
    W=[[t.mid() for t in row[:n]]+[float(i==j) for j in range(n)]
       for i,row in enumerate(A)]
    for i in range(n):
        p=max(range(i,n),key=lambda j:abs(W[j][i]))
        W[p],W[i]=W[i],W[p]
        W[i]=[t/W[i][i] for t in W[i]]
        for j in range(n):
            if i!=j:W[j]=[x-W[j][i]*y for x,y in zip(W[j],W[i])]
    return [[iv(round(x*10**10))/10**10 for x in row[n:]] for row in W]
def check(m):
    def low(l):
        if l<=m:return iv(0)
        return iv(2*(l*l-m*m))/(4*l*l-1)
    def up(j):return (low(j)+low(j+1)+low(j+2))*5/8-iv(3)/4
    def M(i,j):
        if i==j+3:return iv(5)/16
        if i==j+1:return up(j)
        if i==j-1:return 2*low(j)*up(i)
        if i==j-3:return low(j)*low(j-1)*low(j-2)*5/2
        return iv(0)
    def B(i,j):
        mult=M(i,j)
        w=I(max(J[i-3].mag(),R[i-3].mag()))*v*5/16
        c=sum(M(i,h)*J[h]*M(h,j) for h in range(i-3,i+4,2))
        t=(r*J[i]+J[j])*mult
        b0=v*(r*R[i]-R[j])*mult+t*u+(sq(u)+sq(v))*c
        if i==j:b0=b0+r*J[i]
        return b0/w,(t+2*u*c)/w,c/w
    n=N-m
    Y=[[B(i+3,j) for j in range(m,N+9)] for i in range(m,N)]
    X=inverse([[y[0] for y in row] for row in Y])
    maximum=0
    for i,row in enumerate(X):
        costs=[]
        for p in range(3):
            cost=0
            for j in range(n+9):
                val=sum(row[t]*Y[t][j][p] for t in range(n))
                if p==0 and j==i:val=val-1
                cost+=val.mag()
            costs.append(cost)
        maximum=max(maximum,40000*costs[0]+200*costs[1]+costs[2])
    return maximum
errors=[check(m) for m in range(0,N)]
print(max(errors)*1000 < 265*40000*S)
```
