# NLG37-1. Vanishing first-contact low Green slack at the strip scale

## Statement

Use the genuine axial one-puncture alternative of N183 and N241, its two continued total entries and both radial marks. Use the fixed short test
\[
 Z_\sigma(x,T)=\sqrt{x-T}\,U_\sigma(x,T),\quad
 J_\sigma(x)=\max_{1\le |T|\le2,\ {\rm both\ marks}} |Z_\sigma(x,T)|.
\]
At thresholds \(u_+,u_-\in[n,2n]\), let \(K=K(u_+,u_-)\) be the filled compactum of zero and the union of \(\{0<|x|\le1/4:J_\sigma(x)\ge e^{u_\sigma}\}\). Write \(K_s=K(s,s)\), \(\ell=\max_K|x|\), \(d=\operatorname{cap} K\), \(D=1+\log(1/\ell)\). Let \(g\) be the exterior Green function at infinity, extended by zero on the compactum. Let \(\Phi\) be the exterior parameter with disk variable, principal term \(d/z\) and \(\Phi(0)=\infty\).

There is a set of \(n\) of logarithmic density one on which the following holds **uniformly for all of these two thresholds**. Start a single continued marked pair of joint zeros from a fixed compact set of regular finite nonzero coordinates, with either one fixed start or a bounded-mass law there. Stop as in N241 on the first contact with \(K\) in either projection. Additional killing before contact is permitted. On a contact name the contacting position \(x\), the other \(y\), choosing either at a tie. For the positive law,
\[
                  {\bf E}\,{\bf1}_{|y|\le1}\,g(y)
                       =o(\log n/n).                                  \tag{1}
\]
The integrand is zero if killed first. The result covers in particular the absolute-start law of both true ovals. In fact it suffices that the contacting angle has a bounded density, that \(x\) is its ordinary radial value, and that the two actual coordinates are joint zeros with \(y\) outside the interior of \(K\). No independence of the marks, labels or angular variables is needed. This is a bound for a **single** terminal pair. It does not sum multiplicities of low labels.

## 1. Capacity comparison for the actual tests

The compacta are full continua by the maximum principle as in N183. The superlevels for an individual sign have no bounded component separated from zero inside the small disk, using the subharmonic log maximum and the compact bound on the outer circle. One can apply the argument with levels lowered by \(\epsilon\) and pass to nested closures for level points. Each sign uses the maximum over both local lifts, hence no global determination is required. Inclusion and the growth estimate of N183 with its single test \(T=1\) give
\[
 K_{2n}\subset K\subset K_{n/2},\qquad
 \ell\to0,\qquad d\asymp\ell,\qquad D=o(\log n).
\]
Write \(d_s=\operatorname{cap} K_s\) and \(\Delta_n=\log(d_{n/2}/d_{2n})\ge0\). Since \(\log(1/d_s)=o(\log s)\) is nondecreasing, integrating the two translates in \(\log n\) gives
\(\int^{T}\Delta_n\,dn/n=o(\log T)\) with a fixed sufficiently large lower limit. In particular \(\Delta_n\to0\) on a set of logarithmic density one. To choose that set explicitly, on \(2^j\le\log n<2^{j+1}\) discard where \(\Delta_n\) exceeds \(2^{-j}\) plus the square root of its average over this block. The discarded relative lengths tend to zero and the same holds on all initial segments.

Put \(G_n=\sup_{K_{n/2}}g_{K_{2n}}\). Then \(G_n=o(1)\) on this set. Indeed \(f=\Phi_{2n}^{-1}\circ\Phi_{n/2}\) maps the unit disk to itself, fixes zero and has derivative \(e^{-\Delta_n}\) there. Schwarz applied to \(f\), and Schwarz–Pick applied to \(f(z)/z\), give convergence to the identity on compact disks. Every disk \(|z|\le1-\epsilon\) is then contained in the image by Rouché's theorem on \(|z|=1-\epsilon/2\). This proves the claim by the formula for the Green function. Monotonicity gives \(g\le G_n\) on \(K_{n/2}\).

Let
\[
              \eta=\max(2G_n/n,n^{-2})=o(1/n).
\]
On the entire exterior portion \(|\Phi(z)|\le2\) one has for each sign
\[
      e^{-u_\sigma}J_\sigma(\Phi(z))
             \le \exp\{-\min(n/2,(1-|z|)/\eta)\}.                     \tag{2}
\]
On the part between \(K\) and \(K_{n/2}\), compare \(\log J_\sigma-u_\sigma\) with \(-g/\eta\) by subharmonicity. On \(\partial K\) both tests are below or at their own bounds. On \(\partial K_{n/2}\) both are at most \(e^{n/2}\), whereas \(g/\eta\le n/2\). If the two boundaries meet, the same inequalities apply. The Green function is continuous up to a full continuum by the annular exit estimate of N183. Elsewhere use the lower-level test definition or the fixed compact bound for \(1/4\le |x|\le2\); this compact bound follows from the genuine continued fields, including the vanishing square-root factor at \(x=T\). Finally \(g=-\log|z|\ge1-|z|\). This proves (2). In particular the estimate compares each sign to its **own** threshold also at asymmetric levels.

## 2. Deterministic terminal alternative

Take a large fixed \(A\) and \(q=A\eta\). At an ordinary radial contact \(x=\Phi(e^{i\theta})\) let \(L_\theta\) be the maximum of the two terminal lengths
\[
 \int_{1-q}^1
      \left|\frac d{dr}\Phi\big(r\,e^{i(\theta\pm\kappa(1-r))}\big)\right|\,dr,
                  \qquad 0<\kappa<1/10\text{ fixed}.
\]
The limits are the ordinary radial value almost everywhere, by nontangential convergence for the bounded analytic function \(z\Phi(z)\), or by the area estimates of N183. These lengths are finite almost everywhere by univalence and Cauchy–Schwarz. For any low joint label \(y=\Phi(w)\), \(|y|\le1\), put \(v=1-|w|\). At a tie \(g(y)=0\) and we do not need its parameter. We prove
\[
             v<q\qquad\text{or}\qquad |x-y|\le C L_\theta .           \tag{3}
\]
The constants \(C,A\) will be fixed independently of both levels.

Suppose \(v\ge q\), \(|x-y|>C L_\theta\). Draw the two bent paths of N183, ending at \(e^{i\theta}\) and \(w=R e^{i\phi}\), with angles \(\theta\pm\kappa(1-r)\), \(\phi\mp\kappa(R-s)\). Choose signs to increase the shorter angular separation when traced backwards. Start each on \(|\Phi|=2\), calling the physical starting points \(a,b\), and the moving physical coordinates \(\xi,\zeta\). The initial radii \(r_0,s_0\) are \(d/2+O(d\ell)\), and \(R\ge (1-O(\ell))d\). These follow from the expansion near zero. There is one such starting crossing for each path and the remaining path stays within that physical circle, by the expansion and the bound \(|\Phi(z)|\le C_0\ell/|z|\) of N183. The two disk curves are separated at every parameter pair by at least
\[
        c\left(|r-s|+\min(r,s)(1-\min(r,s))\right).
\]
Indeed the opposite bending gives angular separation bounded below by a constant times the sum of the two remaining radial distances, up to the harmless bounded overshoot of \(\pi\). This and \(|r-s|\) give the bound. In particular the paths are disjoint up to and including the distinct physical endpoints. Also \(|\xi-b|,|\zeta-a|\ge c>0\). For example where \(|\xi|\le1\) the assertion is immediate; at larger \(|\xi|\) the radii are comparable with \(d\), so the separation and the small-radius expansion give the uniform bound.

Choose a sign \(\sigma\) attaining its own bound at \(x\). Its chosen weighted determination on the product of the two paths can be taken to agree with the prescribed joint label. The product avoids zero and the diagonal. On the terminal \(x\)-leg,
\[
                |Z_\sigma(x,b)|\ge
         e^{u_\sigma}\big(1-2e^{-A}-C_1 L_\theta\big).                \tag{4}
\]
Indeed use the maximizing short test at \(x\) and a path to \(b\) inside \(1\le|T|\le2\), of bounded length allowing an extra turn for the radial mark. Between depth \(q\) and zero the physical \(x\)-leg is \(O(\ell)\) in position, and the mixed coefficient of N183 is bounded on this rectangle. Its two earlier corner terms are bounded by (2), the integrand by \(C_1 e^{u_\sigma}\). Continuation of the weight can only change its sign when adjusting the choice. This proves (4). The other terminal anchor satisfies \(|Z_\sigma(a,y)|\le e^{u_\sigma-A}\) by (2) and symmetry in the two unweighted coordinates, with the transported mark.

### Single-leg kernel bound

We detail the singular estimate needed here. The Riemann identity of NAP36-kernel §§1–2, on the actual product of the two disjoint paths, reads
\[
 Z(x,y)=Z(x,b)+Z(a,y)-\mathcal R(a,b) Z(a,b)
       -\int_a^x \mathcal R_\xi(\xi,b) Z(\xi,b)\,d\xi
       -\int_b^y \mathcal R_\zeta(a,\zeta) Z(a,\zeta)\,d\zeta.          \tag{5}
\]
Here \(Z=Z_\sigma\), and with \(h^2=-k^2/4\),
\[
 P=(x-\xi)(y-\zeta),\quad Q=(x-y)(\xi-\zeta),\quad \tau=P/Q,
 \qquad
 \mathcal R=\sum_{m\ge0}\frac{(h^2P)^m}{(m!)^2}F_m(\tau),\qquad
 F_m={}_2 F_1(1/2,1/2;m+1;\tau).
\]
We use the germ regular at zero continued **backwards on each individual leg from its terminal endpoint**. This branch rule follows in NAP36-kernel from the terminal sides of the Riemann problem, which both have value one. It uses no bound on the minimum distance of the two whole paths. The bent arcs are simple. For an endpoint not smooth in this parameter, truncate the \(x\)-arc first and take the limit using its finite length, the fixed positive separation for the individual pair and continuity of the Volterra equation, or transport the analytic identity to the endpoint. The estimates below are independent of that individual separation.

On the terminal \(x\)-segment of depth \(q\), \(|\tau|\le C_2 L_\theta/|x-y|\le1/2\) on \(\zeta=b\) by taking \(C\) large. Thus \(|\mathcal R|\le C_3\) and
\[
              |d\mathcal R|\le C_3 |d\xi|/|x-y|                     \tag{6}
\]
there by the regular series, since all positions are bounded. On the \(y\)-leg take the terminal segment \(R-c_0 R(1-R)\le s\le R\) with sufficiently small fixed \(c_0>0\). It lies after the starting point for all large \(n\). Its physical length is bounded by \(C_4 c_0 R(1-R)|\Phi'(w)|\) by local distortion. The one-quarter theorem on a disk of radius \(R(1-R)/2\) gives
\[
                 R(1-R)|\Phi'(w)|\le 8\,{\rm dist}(y,K)
                                               \le 8 |x-y|.
\]
So (6) holds on this terminal \(y\)-leg with \(d\zeta\), with integral \(O(1)\).

On each earlier part use the metric elements
\[
              d\lambda=\frac{|dr|}{r(1-r)}
                    \quad\text{or}\quad
              d\lambda=\frac{|ds|}{s(1-s)}
\]
integrated backwards from the start of the just described terminal segment. There
\[
       |d\log\tau|+|d\log(1-\tau)|+|d\log Q|\le C_5 d\lambda .         \tag{7}
\]
On \(\zeta=b\), use \(1-\tau=(x-b)(\xi-y)/Q\). Both distances \(|\xi-x|,|\xi-y|\) are at least \(c\,r(1-r)|\Phi'|\) at the current parameter by the quarter theorem on a small disk there. For \(x\) this follows because \(x\) is a boundary point, and for \(y\) by the disk separation from \(w\). The distance to \(b\) is bounded below and the same quarter estimate or N183 (4) controls \(|d\xi|\le C\,d\lambda\). On the other leg use the exchanged identity. The only new distance is to its own interior endpoint \(y\), whose parameter is at least \(c\,s(1-s)\) from the running point on this earlier part. This follows from \(R-s\ge c_0 R(1-R)\) and \(s(1-s)\le R(1-R)+R-s\). This proves (7).

In these variables the actual continued kernel obeys
\[
            |\mathcal R|\le C_6 e^{C_6\lambda},\qquad
            |d\mathcal R|\le C_6 e^{C_6\lambda}d\lambda              \tag{8}
\]
on the earlier parts. To see the essential improvement over a large inverse-distance Gronwall bound, put \(F=F_0,\ V=\tau F'\). The hypergeometric equation is exactly
\[
                    dF=V\,d\tau/\tau,\qquad
        dV=(V+F/4)\,d\tau/(1-\tau).
\]
The regular terminal germ and (7) prove (8) for this two-vector. For \(m\ge1\) use the continued identity of NAP36-kernel
\[
 P^m F_m(\tau)=m Q^m\int_0^\tau(\tau-t)^{m-1}F_0(t)\,dt .
\]
In the initial regular region take the line segment in \(|t|\le1/2\) to the base of the earlier path, then the actual continuation. Along a given leg \(|Q|\asymp |x-y|\), and hence \(|Q|\,\sup |t|\le C_7\) and \(|Q|\int |dt|\le C_7(1+\lambda)\) by bounded positions and (7), with \(Q\) evaluated at the running endpoint. These bound the displayed expression by \(m C_8^m(1+\lambda)e^{C_8\lambda}\). Differentiation of the prefactor and polynomial inside the integral costs at most another polynomial in \(m\) and a factor \(C_8\,d\lambda\) after increasing \(C_8\), using \(|Q||d\tau|\le C_7\,d\lambda\); for \(m=1\) include the moving endpoint term. Summing with the factorials proves (8) also for the full kernel. This keeps every monodromy contribution of the leg.

### Contradiction to a low zero away from the terminal length

On the \(x\) earlier part with \(r\ge1/2\), writing \(t=1-r\), (8) costs at most \(C_9(t/q)^{C_9}\) with differential \(C\,dt/t\). On the \(y\) earlier part with \(s\ge1/2\) it costs at most the same with \(t=1-s\) since its initial backward depth is at least \(q\). Use (2) on these two legs. Divided by \(e^{u_\sigma}\), the total contribution is bounded by
\[
 C_{10}\int_1^\infty z^{C_{10}}e^{-A z}\frac{dz}{z}
        + O\big(q^{-C_{10}} e^{-n/2}\big),                            \tag{9}
\]
using \(e^{-\min(n/2,t/\eta)}\le e^{-n/2}+e^{-t/\eta}\). On the parts below radius \(1/2\) the total backward metric lengths are \(O(1+\log(1/q)+D)\); (2) supplies \(e^{-n/2}\) for large \(n\). These parts and the initial corner term cost \(o(1)\) after normalization since \(q\ge n^{-2}\) and \(D=o(\log n)\). The \(y\)-terminal segment costs \(O(e^{-A})\) by (6) and (2). The \(x\)-terminal segment costs \(O(L_\theta/|x-y|)\) by (6). Increase \(C\) in the negation of (3), then \(A\), to make all errors including those of (4) less than \(1/2\) for large \(n\). Here \(L_\theta<|x-y|/C\le2/C\). Formula (5) contradicts \(Z(x,y)=0\). This proves (3).

## 3. Packing without boundary regularity

Write \(\omega\) for equilibrium measure on \(K\), the pushforward of normalized circle measure under the radial values of \(\Phi\). We use the following uniform estimates for the same terminal lengths and ordinary contacts. For every \(p\in K\) and fixed \(C'>0\),
\[
 \int L_\theta^2\,d\theta\le C_{11}\ell^2 q,\qquad
 \big|\{\theta:|x-p|\le C' L_\theta\}\big|
                   \le C_{C'}q\log(1/q).                            \tag{10}
\]
The first follows from Cauchy–Schwarz on the two terminal arcs and univalence, since the physical area of the terminal annulus is \(O(\ell^2)\). On either arc, parameterized by \(t=1-r\), the angular shift is independent of \(\theta\). For \(0<u\le q\), the squared angular \(L^2\) norm of
\[
          \int_{u/2}^{u}
             \frac{|d\Phi((1-t)e^{i(\theta\pm\kappa t)})|}
                  {|\Phi((1-t)e^{i(\theta\pm\kappa t)})-p|}
\]
is at most \(C u\) times the integral of \(|b-p|^{-2}dA(b)\) over the image of that annulus. By N183 (4) this image lies within distance \(C\ell\) of \(p\) and outside distance \(c\ell u^6\). Hence the squared norm is \(O(u\log(1/u))\). Summing the square roots on \(u=2^{-j}q\) gives \(O(\sqrt{q\log(1/q)})\) for the whole terminal integral. If \(|x-p|\le C'L_\theta\), then along the longer arc every denominator is at most \((1+C')L_\theta\). The integral there is at least \(1/(1+C')\). Squared Markov gives (10). This application of univalence integrates a logarithmic derivative against physical area. It avoids counting many neighbors at every possible depth of \(y\).

For clarity, the local Green bound used with (10) is
\[
     |y-x|\le r,\quad x\in\partial K,\quad 0<r\le c_{12}\ell
          \quad\Longrightarrow\quad
     g(y)\le C_{12}\omega(B(x,8r)).                                 \tag{11}
\]
To prove it, use \(g(b)=\int\log|b-p|\,d\omega(p)-\log d\) on the whole plane. Here is a direct justification in this setting. The continuous extension of \(g\) by zero is subharmonic and has positive distributional Laplacian supported on the boundary. For its truncation \((g-\epsilon)_+\), Green's identity on the analytic contour \(g=\epsilon\) gives Laplacian divided by \(2\pi\) equal to the pushforward of uniform angle under \(\Phi(e^{-\epsilon+i\theta})\), since the derivative and arclength factors cancel. Letting \(\epsilon\downarrow0\) gives \(\omega\) by radial convergence. The difference from the logarithmic potential is entire harmonic, constant \(-\log d\) by the expansion at infinity. The equality holds at every point using subharmonic mean limits. In particular the potential is finite at \(x\).

The disk mean inequality for the nonnegative \(g\), first at \(y\) with radius \(r\) and then by containment in the radius \(2r\) disk at \(x\), bounds \(g(y)\) by four times the radius \(2r\) circle mean at \(x\). Subtract \(g(x)=0\) and use the elementary circular logarithmic mean. This yields the bound
\[
  4\int_{|p-x|\le 2r}\log\frac{2r}{|p-x|}\,d\omega(p)
    =4\int_0^{2r}\omega(B(x,t))\,\frac{dt}{t}.
\]
For \(t\le2r\), \(\omega(B(x,t))\le C(t/r)^\gamma\omega(B(x,8r))\) with some absolute \(\gamma>0\). Indeed on paths from infinity surviving up to first arrival at the circle \(2r\) about \(x\), there is a fixed positive conditional chance of hitting \(K\) before leaving \(8r\). For a smaller target one must survive successively many fixed-ratio annuli. At each scale a Brownian subloop winding about \(x\) inside the scaled annulus has a fixed positive probability, and intersects \(K\) by connectedness and \(\max_{p\in K}|p-x|\ge\ell/2\). This is the Brownian loop estimate of N139 used in N209, taking \(c_{12}\) sufficiently small. Take the starting point to infinity, or use the harmonic law from infinity directly. This proves the stated power bound and (11).

Now \(v<q\) costs \(g(y)=-\log(1-v)\le2q\). On the other part of (3), take \(r=C L_\theta\). Where \(r\le c_{12}\ell\), (11) and Fubini with (10) give
\[
        \int \omega(B(x,8C L_\theta))\,d\theta
                                \le C_{13} q\log(1/q).
\]
Where \(r>c_{12}\ell\), (10) gives measure \(O(q)\) and the potential representation gives \(g(y)\le C_{14}D\) for \(|y|\le1\). The bounds apply pointwise to every eligible \(y\) over the given angle, without choosing any matching between different fibers. For the stopped pair from a compact start, completing a projection separately after the stop gives the disk Poisson law from a parameter of modulus \(O(\ell)\). Thus the angle of the contacting coordinate has bounded density, summing either choice at a tie, exactly as in N241 §1. This gives
\[
       {\bf E}\,{\bf1}_{|y|\le1} g(y)
          \le C_{15}\big(q\log(1/q)+Dq\big)=o(\log n/n),
\]
since \(A n^{-2}\le q=o(1/n)\). This proves (1). Averaging asymmetric levels within the block does not change the bound.

## Scope and outstanding issue

The one-puncture, physical growth premise needed for the logarithmic density assertion is invoked as in N183. The proof does not assert it for the unclassified branches of the original problem. The deterministic calculation retains the full \(1/[4(x-y)^2]\) term of the axisymmetric equation. In particular it is invalid simply to assume additive transfer at very close joint zeros. We use the angular logarithmic-derivative estimate there instead. Formula (1) neither compares the two opposite-sign records at such a contact nor supplies the absolute far-height calibration in the strip compensation. The mixed examples do not contradict a low Green estimate alone. No pure uniqueness or exact counterexample follows from this estimate on its own.
