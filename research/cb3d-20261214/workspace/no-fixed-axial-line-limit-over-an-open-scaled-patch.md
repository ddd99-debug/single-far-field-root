# No fixed axial line limit over an open scaled patch of physical common zeros

## Statement

In three real dimensions take \(k>0,\ |d|=1\), the prescribed incident plane \(e^{ikd\cdot X}\) of coefficient one, a bounded nonempty connected open material \(A\) with whole compact connected smooth embedded one-sided boundary and connected own exterior, and the sound-soft total \(U\) with outgoing scattered FF4 convention \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). No restrictions on handles are needed. Choose any origin (dividing out the corresponding constant incident phase), and use real orthonormal axes \(n,v,d\). Put
\[
 w=n+iv,\qquad B=(n-iv)/2,\qquad
 X(t,z,b)=t^2 w+t z d+(b-z^2/2) B,\qquad t,z,b\in\mathbb C.
 \tag{1}
\]
Products are bilinear. Thus \(X^2=2t^2 b,\ d\cdot X=tz\). The limiting real line for \(b\to0,\ |t|\to\infty,\ z=O(1)\) is \(\ell=\mathbb R d\), since \(w\cdot y=0\) specifies this line in real space. Its position is arbitrary by the choice of origin.

Use the two actual signs, obtained on real space from \(U,\overline U\), then continued with a common square root. More precisely use the literal volume potentials
\[
  A_\epsilon(X)=\int_{\bar A}g_\epsilon(y)\,
                 \frac{\exp(\epsilon ik r_y)}{4\pi r_y}\,dy,\qquad
 r_y^2=(X-y)^2,\qquad \epsilon\in\{1,-1\},
 \tag{2}
\]
where the smooth compact density in \(\bar A\) represents \(p-U\) for the plus sign, \(p=e^{ikd\cdot X}\), and \(g_-=\overline{g_+}\). Such a representation is described below. The signed totals are the two signed incident exponentials minus these corrections. The result also holds for **any fixed bounded densities** in (2), independently of how they were obtained.

There cannot exist a sector \(|t|>R,\ |\arg t-\theta_0|<\theta\) of positive opening (which may be shrunk), a nonempty open disk of complex \(z\), and a holomorphic \(b=f(t,z)\) there with the following properties.

* \(f(t,z)\to0\) locally uniformly in the angular and \(z\) parameters as \(|t|\to\infty\). There is no assumed rate or expansion.
* At each such target \(X(t,z,f(t,z))\) the squared distances do not vanish on \(\bar A\), and there is a common square root \(r_y\) continuous in \(y,t,z\). On that determination the two equations
\[
                A_\epsilon(X(t,z,f(t,z)))=e^{\epsilon ik t z}
                    \qquad(\epsilon=1,-1)                            \tag{3}
\]
  hold exactly.

The same exclusion works for just one sign if its incident exponential has positive growth rate \(\Re(\epsilon ik e^{i\theta'}z)>0\) at some interior angle and disk point. The line may touch the wall, even at many points. For a polar limiting line, the argument uses a different scale from a nonpolar incident phase of size \(t^2\). It needs only one moving graph, allows a limiting line meeting the source and does not assume holomorphy through \(t=\infty\). It gives no bound for a single escaping sequence, a degenerating scaled domain, or a nonconstant limiting offset. It does not establish that a general competing real wall supplies such a graph.

## Proof

### Real and complex source conventions

On the real exterior \(p-U\) is smooth to the boundary by smooth Dirichlet regularity. Extend it smoothly into the material by smooth extension across a smooth boundary. Applying \(-\Delta-k^2\) gives \(g_+\) compactly supported in \(\bar A\). The outgoing convolution with \(g_+\) agrees with this extended field by whole-space outgoing uniqueness, and real-space conjugation gives the minus convention. On any complex chart where the squared distances are nonzero on \(\bar A\) and the root is continuously chosen, (2) is holomorphic. This proves the representation claims, with the positive real roots on the real exterior. Throughout the proof we only use (2) on the specified determinations. No inference about one physical field in another field's inaccessible chamber is made.

Write \(t=T\rho\) with \(T\) tending to infinity through all positive real values, and work on a fixed small open bidisk of \(Q=(\rho,z)\) with compact closure within the scaled sector and \(z\) disk, \(\rho\ne0\). Put \(f_T(Q)=f(T\rho,z)\). Pick a sign \(\epsilon\) and the bidisk so
\[
             \phi(Q)=\Re(\epsilon ik\rho z)>4\gamma>0 .
\]
For a pair such a choice is possible since the real part is nonconstant as a function of \(z\). We may retain slightly larger disks. Then \(f_T=o(1)\), with all fixed derivatives on smaller disks by Cauchy.

### A separation in the source

At a real source point \(y\),
\[
 r_y^2=2T^2\rho^2(b-w\cdot y)-2T\rho z\,d\cdot y
                         -2(b-z^2/2) B\cdot y+y^2 .                \tag{4}
\]
Fix \(\delta>0\) small. Split the sources into \(|w\cdot y|<\delta\) and the rest. The first part on the moving graph has modulus at most \(C e^{\gamma T}\) for all sufficiently large \(T\), choosing \(\delta\) small enough depending on the compact disks. Indeed (4) gives \(k|r_y|\le\gamma T\) there after this choice. The absolute value of \(1/r_y\) is bounded by the reciprocal of the distance from \(y\) to the real circle
\[
 \mathcal C_X=\{q\in\mathbb R^3:(X-q)^2=0\}.
\]
For \(X=X_1+iX_2\), in real cylindrical coordinates about \(X_1\) with axis \(X_2\), the modulus of \((X-y)^2\) is the product of \(\sqrt{(r-|X_2|)^2+l^2}\) and \(\sqrt{(r+|X_2|)^2+l^2}\), with \(l\) the axial coordinate and \(r\) the cylindrical radius. The reciprocal distance is uniformly integrable on a fixed real ball. For example the part of any circle inside a fixed enlarged ball has uniformly bounded length and a uniformly bounded number of arcs. For radius at most twice the enlarged ball radius use the full circumference, and for larger circles use the short-arc chord bound on their planar intersection with the ball. The volume within distance \(0<r'<1\) of these arcs in the original ball is at most \(C(r')^2\) by covering with \(O(1/r')\) balls of radius \(2r'\); sum dyadic shells. The singleton case causes no change.

Denote the remaining part of (2) by \(V_T(\rho,z,b)\). It has the following extension. For \(0<|\rho|<\infty,\ z\in\mathbb C,\ |b|<\delta/4\) it is holomorphic on every compact subregion for all sufficiently large \(T\). It is given by a fixed choice of leading roots for the far part of (4). Indeed on the moving graph the ratio of (4) to \(-2T^2\rho^2w\cdot y\) is uniformly near one there for large \(T\). Dividing the given root by \(T\rho\) and by the square root of this ratio near one produces a root of \(-2w\cdot y\) independent of \(T,\rho,z\) by continuity and connectedness in these parameters. For the extended formula multiply that leading root by \(T\rho\) and the root of the ratio near one, which is well defined on any of the stated compact subsets for large \(T\). This reasoning does not require connectivity of the far source part. In particular
\[
 V_{rT}(\rho,z,b)=V_T(r\rho,z,b)\quad(r>0),
 \qquad
 \limsup_{T\to\infty}\frac1T\log\sup |V_T|\le C_K                \tag{5}
\]
on each compact \(\rho\)-annulus \(K\) and \(|b|\le\delta/8,\ |z|\le L\), where \(C_K\) is independent of the fixed \(L\). This follows from (4) after division by \(T^2\) and uniform separation in the denominator. By (3) and the near-source bound, on the original bidisk
\[
 V_T(\rho,z,f_T(Q))=e^{\epsilon ik T\rho z}+O(e^{\gamma T}).          \tag{6}
\]

The Helmholtz equation of the far part takes the exact form
\[
       (\rho\partial_\rho+z\partial_z+1)\partial_b V_T
                   +\partial_z^2 V_T+k^2 T^2\rho^2 V_T=0 .           \tag{7}
\]
To see this, put \(s=t^2,\ u=z/t,\ X=s(w+u d-u^2 B/2)+b B\). The metric \(2ds\,db+s^2du^2\) gives \(\Delta=2\partial_s\partial_b+s^{-1}\partial_b+s^{-2}\partial_u^2\); multiply by \(s\) and use the chain rule at fixed \(u\) for \(\partial_s\).

### Growth rate at zero offset

Define the upper rate \(m(\rho,z)\) at offset zero by
\[
 \lim_{r\downarrow0}\limsup_{T\to\infty}\frac1T\log
 \sup_{\substack{|\rho'-\rho|\le r,\ |z'-z|\le r\\ |b|\le r}}
                |V_T(\rho',z',b)|.
\]
This rate is independent of \(z\). Indeed for fixed sufficiently small \(\rho\) and \(b\) neighborhoods in this definition, the inner limsup with the \(z\)-disk replaced by a disk of arbitrary fixed radius about a fixed center is convex in log radius and bounded above independently of that radius. Use the three-circles inequality in \(z\) before taking the other suprema and the limsup, and (5). A convex function bounded above on the whole real line is constant, and if the rate is \(-\infty\) at any radius the convex inequality gives that value throughout. Different centers compare by inclusion. Then shrink the other two neighborhoods. We write the rate as \(m(\rho)\). It is upper semicontinuous by its definition. On the bidisk, (6) gives
\[
            m(\rho)\ge\phi(\rho,z)>4\gamma,\qquad
            m(r\rho)=r m(\rho)\quad(r>0),                            \tag{8}
\]
the latter by (5) and equivalent shrinking neighborhoods. The homogeneity uses the full range of positive \(T\).

Shrink to a bidisk where \(m(\rho)-\phi(\rho,z)\ge 3\eta>0\). For this, for the same \(\rho\) vary \(z\) inside the original disk to increase \(\phi\) by a fixed positive amount, which works uniformly on a smaller bidisk since \(\rho\ne0\). On the new \(\rho\)-disk choose a point \(\rho_*\) and a smooth upper test \(\Psi\) with \(m\le\Psi\) near \(\rho_*\) and \(m(\rho_*)=\Psi(\rho_*)\). This is possible by maximizing the upper semicontinuous \(m\) minus a sufficiently large multiple of squared distance to the center on a compact subdisk. By (8), differentiating the test on the real radial segment through \(\rho_*\) gives
\[
              2\Re(\rho_*\Psi_\rho(\rho_*))=m(\rho_*)>0 .
\]
Take a complex affine \(L(\rho)\) whose real part is the first-order Taylor polynomial of \(\Psi\) there. In particular \(\rho L'(\rho)\) stays separated from zero locally. For an interior \(z_*\) and a base bidisk of radius \(r\) about \((\rho_*,z_*)\), all sufficiently small \(r\) give
\[
         m-\Re L\le C_0 r^2,\qquad
         \phi-\Re L\le-2\eta,\qquad \gamma-\Re L\le-2\eta,             \tag{9}
\]
decreasing \(\eta\) if necessary. Write \(G=e^{-TL}V_T\). For every such fixed \(r\) we can take a fixed \(b\)-radius \(\delta_r>0\) so small that on the closed base bidisk and \(|b|\le\delta_r\)
\[
 \limsup_{T\to\infty}T^{-1}\log\sup \big(|G|+|G_b|\big)
                              \le (C_0+1)r^2 .                       \tag{10}
\]
Indeed the local rate for values at offset zero is \(m-\Re L\). Use its definition with tolerance less than \(r^2\), compactness of the closed bidisk, a finite subcover with a common positive offset radius and Cauchy for \(G_b\) after halving that radius. The radius may depend arbitrarily on \(r\). By (6) the trace \(G(Q,f_T(Q))\) is \(O(e^{-2\eta T})\).

### Transport away from the moving trace

We show the last bound and (7) force a strict drop in (10) at the center. This step is needed because a moving graph may approach zero much more slowly than \(1/T\).

Use the weight
\[
                    W=\exp(-K T |b-f_T(Q)|).
\]
For a closed concentric base bidisk of radius \(l\le r\), use throughout the **same** offset disk \(|b|\le\delta_r\). Put
\[
      N_l=\sup W|G|,\qquad M_l=\sup W|G_b|/T .
\]
The graph is inside that offset disk on all these bases for large \(T\). Integrate at fixed \(Q\) on the straight segment from \(f_T(Q)\) to \(b\). This gives
\[
                   N_l\le C e^{-2\eta T}+M_l/K .                    \tag{11}
\]
Conjugating (7) gives
\[
  T\rho L' G_b=-(\rho\partial_\rho+z\partial_z+1)G_b
                         -G_{zz}-k^2 T^2\rho^2 G .
\]
With a fixed large constant \(D\ge1\), use Cauchy between the base radii \(l\) and \(l-D/T\) at fixed \(b\), with circles of radius \(D/(2T)\). On these circles the weight changes by a factor at most \(\exp(C K D\sup|df_T|)\le2\) for sufficiently large \(T\), for any fixed \(K,D\). This is where the local uniform convergence of the holomorphic graphs to zero is used. Dividing by \(T^2\) and using the lower bound for \(|\rho L'|\) gives
\[
 M_{l-D/T}\le C_1(D^{-1}+T^{-1})M_l+C_1(1+D^{-2})N_l .
\]
The constant \(C_1\) can be chosen independently of small \(r,\delta_r\) and of \(K,D\). First choose \(D\), then \(K\) sufficiently large to obtain from (11)
\[
            M_{l-D/T}\le\tfrac12 M_l+C_2 e^{-2\eta T} .
\]
Iterating \(\lfloor rT/(2D)\rfloor\) times and using (11) once more yields
\[
 \limsup_{T\to\infty}T^{-1}\log N_{r/2}
       \le\max\left(-2\eta,\,(C_0+1)r^2-\frac{r\log 2}{2D}\right)<0
\]
for a sufficiently small fixed \(r\). On shrinking neighborhoods of the center and \(b=0\), removing \(W\) costs zero in the local rate because \(K\) is fixed and \(f_T\to0\). We conclude \(m(\rho_*)-\Re L(\rho_*)<0\), contradicting equality at the upper contact. This proves the exclusion. \(\square\)
