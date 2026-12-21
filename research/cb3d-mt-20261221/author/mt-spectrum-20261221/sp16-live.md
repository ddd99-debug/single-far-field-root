# Actual mirror zeros at positive distance from the seam

## 1. Physical statement

Use the model wave \(p=e^{iz_{\rm phys}}\), frequency one, the true sound-soft total \(U_A\), and \(M(x,y,z)=(-x,y,z)\). Fix a single complex number \(\eta\) of modulus one. Write
\[
 \begin{split}
    V&=\Re(\eta U_A),\qquad G=\partial_x V,\qquad
          g_\theta(t)=G((b+t)e_\rho(\theta)),\\
    e_\rho(\theta)&=(0,\sin\theta,\cos\theta),\qquad
    \mathcal E=\|F_A-F_A\circ M\|_{L^2(S^2)} .
 \end{split}
\]
The physical chart along the entire circle is that of **sp16-transverse**. Thus \(\rho=\sqrt{y^2+z_{\rm phys}^2}\), \(t=\rho-b\), \(a=(t-x)/\sqrt2,\ u=(t+x)/\sqrt2\), and the own fluid is \(a>H(u,\theta)\) with \(|H|\le B_H u^2\) on a uniform tube. The positive radial opening belongs to the unbounded common exterior. Require fixed upper bounds on \(G,\nabla G\) up to the wall on this tube. Use a positive clearance path from the opening to an enclosing sphere and upper bounds on the complex difference along that path and the sphere, detailed in §4. Every fixed legal exposed configuration admits such choices. For uniform inequalities we use common bounds. No nonzero reading, vanishing boundary jet, or geometric Taylor remainder hypothesis is made.

There are \(t_0>0\), \(c,C>0\) depending on these data such that for distinct \(0<t_j\le t_0\), if
\[
       \partial_t^h g_\theta(t_j)=0
          \quad (0\le h<m_j,\ \theta\in\mathbb S^1),
             \qquad m_j\ge1\ \text{integers},
\]
then for any finite or countable list
\[
              \boxed{\displaystyle
              \mathcal E^2\le C\exp\left[-c\sum_j m_j t_j^2\right].}
                                                                    \tag{LV1}
\]
All derivatives here are evaluated at genuine positive distances. The field used is the original one on its connected exterior. For the conjugated variable \(\sqrt\rho V\), multiplication of \(g_\theta\) by \(\sqrt{b+t}\) leaves the vanishing orders unchanged.

We prove a more general estimate. At **each** \(\theta\), count any certified positive radial zeros with their multiplicities, using each location at most to its actual order. Let \(S(\theta)\) be any nonnegative measurable lower bound for the resulting sum of \(m t^2\), including the value \(+\infty\). The lists, multiplicities, radii, and even the sets of measured angles may vary arbitrarily. Section 2 gives an effective replacement using finite weak signs or small values. For any finite positive nonzero Borel measure \(\nu\) on the angular circle and a measurable cap \(T(\theta)\in[0,\infty]\) define
\[
 \begin{split}
  L(\theta,\phi)&=\log\frac{2}{|e^{i\theta}-e^{i\phi}|},\\
  D(\nu,T)&=\nu(\mathbb S^1)+
      \sup_{\phi\in\mathbb S^1}\int \min(T(\theta),L(\theta,\phi))\,d\nu(\theta),\\
  \mathcal B(\nu,T;S)&=
           \frac{\displaystyle\int\min(S(\theta),T(\theta))\,d\nu(\theta)}
                         {D(\nu,T)} .
 \end{split}                                                       \tag{LV2}
\]
Use only \(D(\nu,T)<\infty\), with \(L=+\infty\) on the diagonal. Then
\[
                  \mathcal E^2\le C\exp[-c\mathcal B(\nu,T;S)] .    \tag{LV3}
\]
One can take the supremum of the budgets over any admissible choices without changing \(C,c\). The denominator accounts for arbitrary angular concentration and even permits point masses with finite caps. Taking normalized length measure and \(T=\infty\) gives
\[
                  \mathcal E^2\le C\exp[-c\operatorname{avg}_\theta S(\theta)],
                                                                    \tag{LV4}
\]
which proves (LV1) in particular. No simultaneous set of radii good at all longitudes is needed.

## 2. Radial Blaschke factors and the finite error rule

Choose \(D\ge2\) sufficiently large from the tube geometry, and set
\[
      \tau=(D+\sqrt w)^{-1},\quad f_\theta(w)=g_\theta(\tau),
          \qquad \Re w>0,\qquad t_0=1/(2D)
\]
with the principal square root. Write \(\tau=\tau_1+i\tau_2\). We use the physical continuation of the **fixed real projection**. Indeed \(\tau_1-|\tau_2|\ge D|\tau|^2\). With \(e_\theta=\partial_\theta e_\rho\), the disks
\[
        X_\omega=(b+\tau_1)e_\rho+
                   \tau_2(\omega_1e_x+\omega_2 e_\theta),
                                      \qquad \omega\in S^2,
\]
have \(t\ge\tau_1,\ a\ge D|\tau|^2/\sqrt2,\ |u|\le C|\tau|\), so they lie in the true fluid with clearance \(c|\tau|^2\). Increase \(D\) to ensure these assertions in the chart. Formula (TR16), expanded, reads
\[
 f_\theta(w)=\operatorname{avg}_{S^2}e^{\tau_2\omega_3}
       \left((1+\tau_2\omega_3)G(X_\omega)
        +\tau_2(\omega_1e_x+\omega_2 e_\theta+i e_\rho)
                                      \cdot\nabla G(X_\omega)\right).
                                                                    \tag{LV5}
\]
The spherical averages give the holomorphic radial Taylor series at \(\tau_2=0\) by \((\Delta+1)G=0\). Equivalently use the wave formula in the two transverse directions and an extra direction with exponential factor. The Cauchy–Riemann equations extend from a neighborhood of the positive real axis by real analyticity along the subdisks down to \(\tau_2=0\). Thus \(f_\theta\) is holomorphic and bounded by a common \(M_0\ge1\) on the right half-plane.

Each selected zero occurs at \(x_j=(1/t_j-D)^2\ge D^2\) with unchanged multiplicity. A finite product of the corresponding factors \(b_x(w)=(w-x)/(w+x)\) to those orders divides \(f_\theta\) with quotient of norm at most \(M_0\), by the maximum principle on the half-plane or after mapping to a disk. At \(|w-1|\le1/4\)
\[
          1-|b_{x_j}(w)|^2
             =\frac{4x_j\Re w}{|w+x_j|^2}\ge 1/x_j\ge t_j^2.
\]
Hence for \(c_0=1/4\), allowing a harmless factor for the error rule,
\[
         |f_\theta(w)|\le 3 M_0 e^{-c_0 S(\theta)}
                                \qquad(|w-1|\le1/4).             \tag{LV6}
\]
Take increasing finite subsums if needed. A divergent radial sum forces the entire \(f_\theta\) to vanish, without any prescribed Taylor information at the seam.

Here is a version of (LV6) for signed pairs. At a given longitude take any finite list of disjoint closed intervals \([t_i^-,t_i^+]\subset(0,t_0]\), allowing degenerate intervals. If \(g_\theta(t_i^-)g_\theta(t_i^+)\le0\), take a root anywhere in the interval. Each interval then pays \((t_i^-)^2\), independently of which endpoint, if any, is zero. More generally suppose there is a point of modulus at most \(\delta_i\) in the interval. This follows from product \(\le\delta_i^2\) by taking a zero or the smaller absolute endpoint value. Let \(I_i\) denote the image interval under \(t\mapsto(1/t-D)^2\). If some additional exact zeros are certified outside these intervals, let \(B_0\) be their finite Blaschke product with multiplicities and \(S_0\) their cost, otherwise put \(B_0=1,\ S_0=0\). Set
\[
 \begin{split}
   \Delta_i&=\min_{v\in I_i}|B_0(v)|\,
              \prod_{j\ne i}\min_{v\in I_i,w'\in I_j}
                                      \frac{|v-w'|}{v+w'},\\
   \xi&=\sum_i\frac{\delta_i}{M_0\Delta_i},\\
   S_{\rm eff}&=\min\left(S_0+\sum_i(t_i^-)^2,\
                                   c_0^{-1}\log^+(1/\xi)\right)
 \end{split}                                                       \tag{LV7}
\]
with infinite log at zero. Indeed at the chosen points \(x_i\in I_i\) interpolate the values of \(f_\theta\) by
\[
  P(w)=\sum_i f_\theta(x_i)
        \frac{B_0(w)\prod_{j\ne i} b_{x_j}(w)}
             {B_0(x_i)\prod_{j\ne i} b_{x_j}(x_i)} .
\]
This has norm at most \(M_0\xi\). Divide \(f_\theta-P\) by \(B_0\prod_i b_{x_i}\). Its quotient has norm at most \(M_0(1+\xi)\). For \(\xi\le1\) the triangle inequality gives (LV6) with \(S_{\rm eff}\), and otherwise the original bound suffices. Thus one may use the best such lower bound at each longitude. In the exact case with overlapping intervals one may count any actual root with total credit at most its known multiplicity. In particular fractional interval credits whose sums at every point are at most one are valid even when intervals share endpoints.

The measured endpoints themselves may have two different angular positions \(\theta_i^-,\theta_i^+\). If their product at their actual positions is \(\le d_i^2\), (LV7) is valid at a target angle \(\theta\) with
\[
        \delta_i=d_i+B_\theta
             \max_\pm\operatorname{dist}_{\mathbb S^1}(\theta_i^\pm,\theta),
       \qquad B_\theta=(b+t_0)\sup_{\rm tube}|\nabla G| .
\]
In the same-sign case transfer the smaller endpoint. In the opposite-sign case either the two transferred endpoint values bracket zero, or at least one has changed sign and its new modulus is bounded by its change. This accounts explicitly for angular displacement when the two samples do not lie on a common ray.

## 3. A bounded analytic function on the angular cylinder

At the real opening \(t_*=(D+1)^{-1}\), \(x=0\), there is a fixed collar inside the fluid at all longitudes. The harmonic lift \(e^v G\) in four dimensions gives a holomorphic extension to a fixed complex neighborhood of this compact circle with uniform bounds: apply the Poisson formula on fixed real balls, taking the radius of the complex balls small enough to keep the kernel denominator away from zero. The analytic polar substitution and periodicity yield constants \(a_*>0,\ \gamma\in(0,1/4]\) such that
\[
         \theta\longmapsto f_\theta(w)\quad\text{is periodic,
         holomorphic and bounded by } M_1
\]
for \(|\Im\theta|\le3a_*\), uniformly for \(|w-1|\le\gamma\), taking \(M_1\ge3M_0\). For real angles this continuation agrees with (LV5) by the identity on the positive radial segment. The angular width here is fixed because this step is made at the interior opening.

We prove the estimate
\[
   |f_z(w)|\le M_1\exp[-c_1\mathcal B(\nu,T;S)]
         \quad\text{for }|\Im z|\le a_*/2,\quad |w-1|\le\gamma . \tag{LV8}
\]
Fix \(w\) and write \(a'=a_*\) in this argument. If the angular function is identically zero the estimate is immediate. Otherwise let
\(H(z)=\log(M_1/|f_z(w)|)\ge0\), with \(+\infty\) at its zeros. This is harmonic away from the zeros and has unit logarithmic singularities counted with multiplicity. We give the potential estimate including the case of point masses in (LV2).

On the periodic cylinder \(|\Im z|<2a'\) use the positive Green kernel with logarithmic singularity of coefficient one and zero boundary values. Explicitly, with \(g(z)=\exp(\pi(z+2ia')/(4a'))\),
\[
   \mathcal G(z,\zeta)=
     \sum_{k\in\mathbb Z}
          \log\left|
           \frac{g(z)-\overline{g(\zeta+2\pi k)}}
                {g(z)-g(\zeta+2\pi k)}
              \right| .
\]
The exponential maps the unwrapped strip into the upper half-plane. The terms are positive in the interior, vanish on its horizontal boundaries, and decay exponentially as \(|k|\to\infty\) for bounded real representatives of \(z,\zeta\), by expansion at zero and infinity. Thus the series gives the claimed kernel by periodicity and by its local logarithm. For \(|\Im\zeta|\le a'\) we have
\[
   \mathcal G(z,\zeta)\ge c_2>0\quad (|\Im z|\le a'/2),\qquad
   \mathcal G(\theta,\zeta)\le C_2+L(\theta,\Re\zeta)
                                      \quad(\theta\text{ real}).
\]
Indeed the lower bound follows from strict positivity on compact substrips and the divergent diagonal limit. For the upper bound subtract the local logarithm, and use that the planar distance to \(\zeta\) is at least the circular horizontal distance for nearest representatives.

Let \(\zeta_j\) be the finitely many zeros in \(|\Im\zeta|\le a'\) in one period, now repeated with multiplicity. The difference
\(H_0=H-\sum_j\mathcal G(\cdot,\zeta_j)\)
extends harmonically across these zeros. It is nonnegative by the minimum principle on the larger cylinder: the boundary values are nonnegative and all remaining punctures have positive divergent limits. A zero on the outer boundary has the same nonnegative lower limit there. Consequently for every \(|\Im z_*|\le a'/2\) with \(H(z_*)<\infty\),
\[
       \#\{\zeta_j\}\le H(z_*)/c_2,\qquad
        \sup_{\theta\ {\rm real}} H_0(\theta)\le C_3 H(z_*).
\]
For the second assertion apply the positive harmonic Harnack inequality on a fixed finite chain of disks in the inner cylinder, or its immediate Poisson kernel bound. The constant is independent of \(w\), the locations and number of the zeros, and the measure.

Since \(H(\theta)\ge c_0 S(\theta)\) by (LV6), and truncation of a sum of nonnegative terms is bounded by the sum of the truncations,
\[
 \begin{split}
   c_0\int\min(S,T)\,d\nu
       &\le\int\min(H,T)\,d\nu\\
       &\le C_3 H(z_*)\nu(\mathbb S^1)
           +\sum_j\int\big(C_2+\min(T(\theta),L(\theta,\Re\zeta_j))\big)
                                                       \,d\nu(\theta)\\
       &\le C_4 H(z_*)D(\nu,T).
 \end{split}
\]
The inequalities apply also at atoms which are zeros by using the stated extended values. A point with \(H(z_*)=\infty\) already has the desired bound. This proves (LV8). The logarithmic self-interaction of an angular sample in this proof is paid only up to its own cap \(T(\theta)\).

## 4. Real Cauchy data and the outgoing estimate

Near \(Y_*=(b+t_*) e_z\) the analytic Cartesian substitutions on the mirror are
\[
   t=(z_{\rm phys}^2+y^2)^{1/2}-b,\qquad
   \theta=\arctan(y/z_{\rm phys}),\qquad w=(1/t-D)^2
\]
with branches chosen at the positive real center. A fixed complex bidisk is therefore covered by (LV8). Let \(\mathcal W=\eta(U_A-U_A\circ M)\) in the unbounded common exterior and \(V_\Delta=\Re\mathcal W,\ J_\Delta=\Im\mathcal W\). The Cauchy data of \(V_\Delta\) on this mirror patch are \(0,2G\). For real points in a sufficiently small fixed ball about \(Y_*\) one has
\[
    V_\Delta(x,y,z_{\rm phys})
      =2x\operatorname{avg}_{S^2}
          G(0,y+i x\omega_1,z_{\rm phys}+i x\omega_2)\cos(x\omega_3).
\]
The coefficients after factoring \(2x\) are
\((-1)^j(\partial_y^2+\partial_{z_{\rm phys}}^2+1)^jG/(2j+1)!\)
at powers \(x^{2j}\) by the spherical moments, which gives precisely the analytic Cauchy recursion. Thus (LV8) bounds the real difference by \(C e^{-c_1\mathcal B}\) on the starting ball.

Choose a radius \(r>0\) for that ball, and an enclosing sphere of radius \(R\). Use chains from \(Y_*\) of at most \(J\) steps of length at most \(r/2\), ending within \(r/2\) of each sphere point, with all balls of radius \(4r\) in the unbounded common exterior and a bound \(M_{\rm path}\) on \(|\mathcal W|\) there. Decrease \(r\) as necessary. For a fixed accessible opening, paths and compactness of the sphere give the required finite choices. These are the path priors of the result. Orthogonal homogeneous harmonic expansion of \(e^v V_\Delta\) gives logarithmic convexity of spherical quadratic means in log radius at \(r,2r,4r\). The mean value estimate on radius \(r/2\) then bounds the supremum on the next ball by \(16e^{5r/2}\) times the geometric mean of the current small bound and \(M_{\rm path}\). After the finite chain, the supremum of \(V_\Delta,\partial_\nu V_\Delta\) on the sphere is at most \(C\exp[-c_1 2^{-J}\mathcal B]\) by the interior gradient estimate. The corresponding imaginary quantities are bounded by the path priors.

The actual incidence is invariant under \(M\), so the complex difference is outgoing with the prescribed normalization \(e^{iR}/(4\pi R)\). Taking the conserved imaginary Green flux to infinity gives
\[
     \mathcal E^2/(16\pi^2)
        =\int_{|X|=R}(V_\Delta\,\partial_\nu J_\Delta
                                 -J_\Delta\,\partial_\nu V_\Delta)\,dS .
\]
This proves (LV3), and hence (LV4) and (LV1). When the budget diverges, take the corresponding limiting bound zero. If using cutoffs in the data, apply the inequality to finite lower budgets and take the supremum. The argument has used the real Cauchy observation and the complex radiation condition on the same physical solution.

## 5. Nonuniform rings, sparse longitude sets, and finite samples

Here are several direct uses of the estimate.

**Moving rings and angular overlaps.** On a measurable set \(A_j\) of longitudes the \(j\)-th tested radius may be any measurable \(t_j(\theta)\in(0,t_0]\), with angularly dependent certified order \(m_j(\theta)\). No order of the rings as graphs is needed. If different records at the same longitude and radius do not exceed the actual multiplicity in total, (LV4) yields
\[
       \mathcal E^2\le C\exp\left[-c\sum_j
         \int_{A_j}m_j(\theta)t_j(\theta)^2\,\frac{d\theta}{2\pi}\right].
                                                                    \tag{LV9}
\]
Only nonnegative integration is used. Duplicate certifications of an identical order at one point justify that order just once. The sets \(A_j\) may change completely from ring to ring. If \(t_j(\theta)\ge c_* t_j^0\) and \(m_j(\theta)\ge m_j^0\), then the corresponding cost is at least \(c_*^2 |A_j|m_j^0(t_j^0)^2/(2\pi)\). Thus angular distortion need not be small, and the angular mass can also tend to zero.

More generally with a parametrization \((\theta,t)=(\phi(s),r(s))\) and a \(C^1\) circular projection \(\phi\), integrate \(m(s)r(s)^2|\phi'(s)|\,ds/(2\pi)\), subject to the same counting rule. This follows by ordinary change of variables on the countably many intervals of nonzero angular derivative, splitting at the period if necessary. The zero-derivative set contributes zero to this formula. A winding curve need not be given as a single graph. The orders used must be certified in the radial derivative. For instance on a smooth arc, vanishing of the function and successive normal derivatives through order \(m-1\) along the arc implies the same order in every direction by differentiating in the tangential variable in normal coordinates. At an isolated angular sample this last inference would require the missing mixed derivatives.

For weak signs one can use measurable endpoint radii at each longitude in disjoint radial bands and count \((t_i^-)^2\) as in §2. Either orientation is allowed separately for each pair. Two closed curves in the respective inner and outer parts of a band, each projecting onto the whole circle, with nonpositive values on one and nonnegative values on the other, bracket a root in every radial fiber regardless of their angular parametrizations. A product of values at unrelated angular positions with no such sign information cannot directly be counted as a radial zero. For example the scalar function \(\cos\theta\) has opposite values across an angular shift by \(\pi\) at every radius and has no radial zero at almost every angle. This is a warning about sign logic only. Formula (LV7) gives the valid angular-error alternative.

**A set of positive length, even if very short.** If \(A\) has length \(0<\delta\le2\pi\), take its normalized length measure and \(T=\infty\). For every \(\phi\) the whole-circle length of \(\{L(\cdot,\phi)>v\}\) is at most \(C e^{-v}\) for \(v>0\). Thus layer-cake integration bounds \(D(\nu,T)\) by \(C(1+\log(2\pi/\delta))\). In particular
\[
    \mathcal E^2\le C\exp\left[-\frac{c\,\operatorname{avg}_{A} S}
                                        {1+\log(2\pi/\delta)}\right].
                                                                    \tag{LV10}
\]
The same reasoning applies to any probability measure with \(\nu(B(\phi,r))\le A_0 r^\beta\) for \(0<r\le1\), \(\beta>0\). Its denominator is finite by integration of \(\min(1,C^\beta A_0 e^{-\beta v})\) on the tail, so even a length-zero support can suffice.

**Finite lists of distinct longitudes.** Suppose there are \(m\) directions \(\theta_i\) with pairwise circular distances at least \(\delta/m\), \(0<\delta\le2\pi\). Use uniform point masses and \(T=m\). The mass of \(\{L(\cdot,\phi)>v\}\) is at most \(\min(1,1/m+C e^{-v}/\delta)\) by packing on an arc. Integrate for \(0\le v\le m\), obtaining
\[
       \mathcal E^2\le C\exp\left[-\frac{c}{1+\log(2\pi/\delta)}
                 \frac1m \sum_{i=1}^{m}\min(m,S(\theta_i))\right].
                                                                    \tag{LV11}
\]
Thus \(m\) quasi-uniform angular samples each with radial cost at least \(m\) already give \(C e^{-cm}\) with fixed separation constant. This is finite in both variables when the radial tests are finite. For instance choose distinct radial samples or disjoint sign intervals at each selected longitude to supply a total at least \(m\) in that fiber by (LV6) or (LV7). The choices need not agree between fibers.

For arbitrary angular clustering, nonuniform weights and different caps in (LV2) remain available. In particular if the radial costs are infinite on \(m\) distinct longitudes, there is an estimate \(C e^{-cm}\) independent even of the angular separations. Indeed use uniform point masses with common finite cap \(T_*\) and let \(T_*\to\infty\). For each fixed finite list all except at most one point are a distance at least half the minimum separation from any \(\phi\). Hence the denominator is bounded above by \(T_*/m+C_{\rm list}\), and the numerator equals \(T_*\). Any infinite set of distinct longitudes with divergent radial costs therefore forces complete complex equality.

## 6. Addition of the real transverse budget

If in addition (TR1) holds, namely
\(\partial_t^j\partial_x V(0,0,\theta)=0\)
at the seam in \((x,t,\theta)\) coordinates for every \(j\) and all \(\theta\), let \(C_n\) be any of the running transverse constants of (TC10) in **sp16-transverse-cost**. They pay for averaged best approximation of the graph by one-variable polynomials in \(u\) with arbitrary angular coefficients. With the fixed extra low bounds of that theorem,
\[
  \boxed{\displaystyle
       \mathcal E^2\le C\exp\left[-c\left(
          \mathcal B(\nu,T;S)+\sum_{j\ge2}\frac1{j C_{2^j}^2}
                                    \right)\right].}             \tag{LV12}
\]
Take the geometric mean of (LV3) and (TC11). No independence between the two bounds is needed. In particular the first term may be taken to be \(\sum_j m_jt_j^2\) for full rings, or any of the moving and finite-list variants. The estimate also applies with the finite running costs through a given order or with the sparse cap budget of (TR3)–(TR4) in place of the series, under their respective assumptions. The constants do not depend on the sample count, orders, spacings or the chosen running values.

For example, when the second periodic gap in (PG2) of **sp16-pc-gap** is \(\sigma>0\) with the geometric data there, (PG3) and (LV3) give the necessary bound \(\mathcal B(\nu,T;S)\le C(1+\sigma^{-P})\), without (TR1). Under (TR1), (LV12) bounds the joint cost by the same type of expression. This last consequence is conditional on the indicated periodic gap and does not apply automatically at the vanishing-pencil construction (PC11).

The mass \(\sum m_jt_j^2\) here has the same positive-radius scaling as the circular moving-pole calculation for (LP2), but (LV1) requires no assumption about the source model or the method used to enforce the readings. In particular arbitrarily close **exact** positive-radius zeros do not require separation for (LV1). An error model for nearly colliding samples must still account for the separation loss in (LV7) or supply another verified argument. A finite budget is a necessary condition when the true far fields differ, and does not by itself construct a material carrying the list. No zero of an auxiliary solution is counted unless the actual mirror reading on the physical exterior has been proved to have that zero.

## 7. Finite angular sampling without any shared ray between the radii

There is another finite version of (LV1) that permits an **independent angular grid on every radius**, even if the grids are pairwise disjoint. Radii may have distinct prescribed multiplicities. A very close radial cluster can require a larger angular grid in this version. We state the dependence explicitly.

First, if at a fixed positive radius \(t_j\) each of the derivatives through order \(m_j-1\) vanishes on an infinite set of distinct longitudes, it vanishes on the entire circle by angular analyticity inside the fluid. Those infinite sets may be different. Here we treat the finite case. Retain \(J\) distinct radii \(t_1,\ldots,t_J\le t_0\) with \(m_j\ge1\) and set
\[
  S_*=\sum_{j=1}^{J}m_j t_j^2,\qquad
  x_j=(1/t_j-D)^2,\quad
  w_j(z)=x_j\frac{1+z}{1-z},\qquad
  B_j(w)=\prod_{i\ne j}b_{x_i}(w)^{m_i}.
\]
There exist constants \(\gamma_0,r_0>0\) and \(M_2\ge M_0\) depending only on the fixed data such that
\[
      (\vartheta,z)\longmapsto f_\vartheta(w_j(z))
\]
is holomorphic and bounded by \(M_2\) on \(|\vartheta-\theta|\le 2\gamma_0 t_j,\ |z|\le r_0\) around each real \(\theta\). Indeed the real point \((b+t_j)e_\rho(\theta)\) has clearance at least \(c t_j\) by the quadratic graph. The harmonic lift and the rescaled Poisson kernel give a complex ball of radius \(c' t_j\) with uniform bound. Also
\[
   \frac{\tau(w_j(z))}{t_j}
     =\left[D t_j+(1-Dt_j)\sqrt{(1+z)/(1-z)}\right]^{-1}
     =1+O(|z|)
\]
uniformly in \(j\) for \(|z|\) small. This proves the claim by the analytic polar substitution. It uses the local small complex ball at each radius, in addition to the fixed interior cylinder of §3.

Define the computable positive numbers
\[
    A_j=\sum_{h=0}^{m_j-1}\sum_{l=0}^h
         r_0^{-l}\left|[z^{h-l}]\,\frac1{B_j(w_j(z))}\right| .    \tag{LV13}
\]
Only Taylor coefficients at zero are needed. In particular we require no zero-free disk of radius \(r_0\) for \(B_j(w_j(z))\). The constant term is nonzero by distinctness of the radii. At \(t_j\) measure the radial jets of orders \(0,\ldots,m_j-1\) on a set of distinct longitudes \(\Theta_j\), all zero. For a target longitude \(\theta\), let \(k_j(\theta)\) count the members of \(\Theta_j\) within circular distance \(\gamma_0 t_j\). Then one may use in (LV3)
\[
 \begin{split}
      \xi(\theta)&=\frac{M_2}{M_0}
                              \sum_{j=1}^J A_j 2^{-k_j(\theta)},\\
      S(\theta)&=\min\{ S_*,c_0^{-1}\log^+(1/\xi(\theta))\}.
 \end{split}                                                       \tag{LV14}
\]
In fact \(a_{jl}(\vartheta)=[z^l]f_\vartheta(w_j(z))\) is bounded by \(M_2 r_0^{-l}\) in the indicated angular disk by Cauchy. The supplied real radial jets give zeros of each \(a_{jl}\) there for \(l<m_j\) at all counted positions. Division by the angular disk Blaschke factors gives
\[
              |a_{jl}(\theta)|\le M_2 r_0^{-l} 2^{-k_j(\theta)}.
\]
The angular disk radius is \(2\gamma_0 t_j\) and the positions are at most half that radius from its center. Different sample sets for the different derivatives are permissible if they yield the same bound on the coefficients \(a_{jl}\), which are triangular linear combinations of the radial jet.

For the radial interpolation at the fixed target longitude use
\[
  P(w)=\sum_{j=1}^{J} B_j(w)
       \sum_{h=0}^{m_j-1} b_{x_j}(w)^h
        [z^h]\frac{f_\theta(w_j(z))}{B_j(w_j(z))}.
\]
All other summands vanish to order at least \(m_j\) at \(x_j\). The \(j\)-th summand gives precisely the required jet since \(b_{x_j}(w_j(z))=z\). The bound on \(a_{jl}\) and (LV13) show \(\|P\|_\infty\le M_0\xi(\theta)\). Divide \(f_\theta-P\) by the full product and argue as in (LV7). This proves (LV14).

For example, take
\[
       k_j^*=\left\lceil
           \frac{c_0 S_*+\log(2J M_2 A_j/M_0)}{\log2}
              \right\rceil .
\]
One may take \(M_2=M_0\) by increasing the common initial upper bound once. An equally spaced grid on the \(j\)-th circle with at least
\(\lceil\pi(k_j^*+1)/(\gamma_0 t_j)\rceil\) points supplies \(k_j(\theta)\ge k_j^*\) for all \(\theta\). The grid can be rotated arbitrarily and independently on each circle. Then (LV14) recovers the full \(S_*\) in (LV1) from these finite samples alone. More generally require the counts only on a positive length set and apply (LV10). For \(m_j=1\) the angular zeros can themselves be certified by disjoint weak-sign intervals **in angle** on that circle: count only intervals wholly inside the angular window, and allow the root anywhere in each interval.

An effective perturbation rule also follows. At the \(k\) counted positions for the \(j\)-th radius, suppose
\[
     |a_{jl}(\vartheta_i)|\le M_2 r_0^{-l}\delta_{ji}
                                        \qquad(0\le l<m_j).
\]
Write \(z_i=(\vartheta_i-\theta)/(2\gamma_0 t_j)\) with nearest angular representatives. In (LV14) one can replace \(2^{-k_j(\theta)}\) by
\[
 \min\left(1,\ 2^{-k_j(\theta)}+
     2\sum_i\delta_{ji}
       \prod_{i'\ne i}
            \left|\frac{1-z_i z_{i'}}{z_i-z_{i'}}\right|\right).
                                                                    \tag{LV15}
\]
Indeed repeat the interpolation proof of (LV7) with disk factors \((z-z_i)/(1-z_i z)\) for each \(a_{jl}\) in the angular disk, before doing the radial interpolation. The full product of angular factors evaluated at the center has modulus at most \(2^{-k_j(\theta)}\). The bound is the norm of the interpolant plus the error after division by all factors. For instance at multiplicity one a true zero at a displaced radius \(t_j+\Delta t_i\) on that longitude yields \(\delta_{ji}\le\sup|\nabla G|\,|\Delta t_i|/M_2\) whenever the connecting segment stays in the chart opening. Thus this finite version also covers departures from circularity when the displacement errors pay (LV15). For exact noncircular profiles with an entire angular projection, the direct counting in §5 avoids this conditioning loss.
